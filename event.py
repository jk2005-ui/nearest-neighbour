"""Simulation Events

This file should contain all of the classes necessary to model the different
kinds of events in the simulation.
"""
# TODO: REMOVE DOCTESTS
from __future__ import annotations
from typing import List
from rider import Rider, WAITING, CANCELLED, SATISFIED
from dispatcher import Dispatcher
from driver import Driver
from location import deserialize_location, Location
from monitor import Monitor, RIDER, DRIVER, REQUEST, CANCEL, PICKUP, DROPOFF


class Event:
    """An event.

    Events have an ordering that is based on the event timestamp: Events with
    older timestamps are less than those with newer timestamps.

    This class is abstract; subclasses must implement do().

    You may, if you wish, change the API of this class to add
    extra public methods or attributes. Make sure that anything
    you add makes sense for ALL events, and not just a particular
    event type.

    Document any such changes carefully!

    === Attributes ===
    timestamp: A timestamp for this event.

    === Precondition ===
    No two events will have the same timestamp
    """
    timestamp: int

    def __init__(self, timestamp: int) -> None:
        """Initialize an Event with a given timestamp.

        @type self: Event
        @type timestamp: int
            A timestamp for this event.
            Precondition: must be a non-negative integer.
        @rtype: None

        >>> Event(7).timestamp
        7
        """
        self.timestamp = timestamp

    # The following six 'magic methods' are overridden to allow for easy
    # comparison of Event instances. All comparisons simply perform the
    # same comparison on the 'timestamp' attribute of the two events.
    def __eq__(self, other: Event) -> bool:
        """Return True iff this Event is equal to <other>.

        Two events are equal iff they have the same timestamp.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first == second
        False
        >>> second.timestamp = first.timestamp
        >>> first == second
        True
        """
        return self.timestamp == other.timestamp

    def __ne__(self, other: Event) -> bool:
        """Return True iff this Event is not equal to <other>.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first != second
        True
        >>> second.timestamp = first.timestamp
        >>> first != second
        False
        """
        return not self == other

    def __lt__(self, other: Event) -> bool:
        """Return True iff this Event is less than <other>.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first < second
        True
        >>> second < first
        False
        """
        return self.timestamp < other.timestamp

    def __le__(self, other: Event) -> bool:
        """Return True iff this Event is less than or equal to <other>.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first <= first
        True
        >>> first <= second
        True
        >>> second <= first
        False
        """
        return self.timestamp <= other.timestamp

    def __gt__(self, other: Event) -> bool:
        """Return True iff this Event is greater than <other>.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first > second
        False
        >>> second > first
        True
        """
        return not self <= other

    def __ge__(self, other: Event) -> bool:
        """Return True iff this Event is greater than or equal to <other>.

        >>> first = Event(1)
        >>> second = Event(2)
        >>> first >= first
        True
        >>> first >= second
        False
        >>> second >= first
        True
        """
        return not self < other

    def __str__(self) -> str:
        """Return a string representation of this event.

        """
        raise NotImplementedError("Implemented in a subclass")

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Do this Event.

        Update the state of the simulation, using the dispatcher, and any
        attributes according to the meaning of the event.

        Notify the monitor of any activities that have occurred during the
        event.

        Return a list of new events spawned by this event (making sure the
        timestamps are correct).

        Note: the "business logic" of what actually happens should not be
        handled in any Event classes.

        """
        raise NotImplementedError("Implemented in a subclass")


class RiderRequest(Event):
    """A rider requests a driver.

    === Attributes ===
    rider: The rider.
    """
    rider: Rider

    def __init__(self, timestamp: int, rider: Rider) -> None:
        """Initialize a RiderRequest event.

        """
        super().__init__(timestamp)
        self.rider = rider

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Assign the rider to a driver or add the rider to a waiting list.
        If the rider is assigned to a driver, the driver starts driving to
        the rider.

        Return a Cancellation event. If the rider is assigned to a driver,
        also return a Pickup event

        >>> event = Event(0)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> dispatcher = Dispatcher()
        >>> monitor = Monitor()
        >>> rider_request = RiderRequest(event.timestamp, Peter)
        >>> print(rider_request.do(dispatcher, monitor)[0])
        2 -- Peter: Cancel request
        """
        monitor.notify(self.timestamp, RIDER, REQUEST,
                       self.rider.id, self.rider.origin)
        events = []
        driver = dispatcher.request_driver(self.rider)
        if driver is not None:
            travel_time = driver.start_drive(self.rider.origin)
            events.append(Pickup(self.timestamp + travel_time,
                                 self.rider, driver))
        events.append(Cancellation(self.timestamp + self.rider.patience,
                                   self.rider))
        return events

    def __str__(self) -> str:
        """Return a string representation of this event.
       >>> event = Event(2)
       >>> Tom = Rider('Tom', Location(2, 4), Location(3, 4), 6)
       >>> rider_request = RiderRequest(event.timestamp, Tom)
       >>> str(rider_request)
       '2 -- Tom: Request a driver'
       """
        return f"{self.timestamp} -- {self.rider}: Request a driver"


class DriverRequest(Event):
    """A driver requests a rider.

    === Attributes ===
    driver: The driver.
    """
    driver: Driver

    def __init__(self, timestamp: int, driver: Driver) -> None:
        """Initialize a DriverRequest event.

        """
        super().__init__(timestamp)
        self.driver = driver

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Register the driver, if this is the first request, and
        assign a rider to the driver, if one is available.

        If a rider is available, return a Pickup event.

        >>> event_1 = Event(7)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> dispatcher_1 = Dispatcher()
        >>> monitor_1 = Monitor()
        >>> driver_request_1 = DriverRequest(event_1.timestamp, David)
        >>> driver_request_1.do(dispatcher_1, monitor_1)
        []
        >>> dispatcher_1.request_driver(Peter) == David
        True
        """
        # Notify the monitor about the request.
        monitor.notify(self.timestamp, DRIVER, REQUEST,
                       self.driver.id, self.driver.location)
        rider = dispatcher.request_rider(self.driver)
        events = []
        # Request a rider from the dispatcher.
        if rider is not None:
            travel_time = self.driver.start_drive(rider.origin)
            events.append(Pickup(self.timestamp + travel_time,
                                 rider, self.driver))
        return events

    def __str__(self) -> str:
        """Return a string representation of this event.
        >>> event_1 = Event(7)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> driver_request_1 = DriverRequest(event_1.timestamp, David)
        >>> str(driver_request_1)
        '7 -- David: Request a rider'
        """
        return f"{self.timestamp} -- {self.driver}: Request a rider"


class Cancellation(Event):
    """A cancellation changes a waiting rider to a cancelled rider.

    === Attributes ===
    rider: The rider.
    """
    rider: Rider

    def __init__(self, timestamp: int, rider: Rider) -> None:
        """Initialize a Cancellation event.
        """
        super().__init__(timestamp)
        self.rider = rider

    def __str__(self) -> str:
        """Return a string representation of this event.
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> cancellation_1 = Cancellation(event_1.timestamp, Peter)
        >>> str(cancellation_1)
        '7 -- Peter: Cancel request'
        """
        return f"{self.timestamp} -- {self.rider}: Cancel request"

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Register the rider.

        If the rider has already been picked up, then they are satisfied and
        cannot be cancelled.
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> cancellation_1 = Cancellation(event_1.timestamp, Peter)
        >>> dispatcher_1 = Dispatcher()
        >>> monitor_1 = Monitor()
        >>> cancellation_1.do(dispatcher_1, monitor_1)
        []
        """
        # Rider can cancel the ride only of the rider is waiting
        # Notify the monitor the Cancellation event
        monitor.notify(self.timestamp, RIDER, CANCEL,
                       self.rider.id, self.rider.origin)
        dispatcher.cancel_ride(self.rider)
        return []


class Pickup(Event):
    """A pickup event let driver pickup rider.

    === Attributes ===
    driver: A driver
    rider: A rider
    """
    rider: Rider
    driver: Driver

    def __init__(self, timestamp: int, rider: Rider, driver: Driver) -> None:
        """
        Initialize a pickup event.
        """
        Event.__init__(self, timestamp)
        self.driver = driver
        self.rider = rider

    def __str__(self) -> str:
        """Return a string representation of this event.
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> pickup_1 = Pickup(event_1.timestamp, Peter, David)
        >>> str(pickup_1)
        '7 -- David: Pickup Peter'
        """
        return f"{self.timestamp} -- {self.driver}: Pickup {self.rider}"

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Change driver's location to rider's location if rider is waiting.

        If rider has cancelled, a new DriverRequestEvent is scheduled.

        >>> dispatcher_1 = Dispatcher()
        >>> monitor_1 = Monitor()
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> John = Rider('John', Location(1,2), Location(3,4), 2)
        >>> dispatcher_1.request_driver(John)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> pickup_1 = Pickup(event_1.timestamp, Peter, David)
        >>> isinstance(pickup_1.do(dispatcher_1, monitor_1)[0], Dropoff)
        True
        >>> dispatcher_1.cancel_ride(Peter)
        >>> isinstance(pickup_1.do(dispatcher_1, monitor_1)[0], DriverRequest)
        True
        """
        self.driver.end_ride()
        events = []
        if self.rider is not None:
            # Notify the Pickup event for driver
            monitor.notify(self.timestamp, DRIVER, PICKUP,
                           self.driver.id, self.driver.location)
            if self.rider.status == WAITING:
                # Change the status to satisfied when the driver has arrived
                self.rider.status = SATISFIED
                travel_time = self.driver.start_ride(self.rider)
                monitor.notify(self.timestamp, RIDER, PICKUP,
                               self.rider.id, self.rider.origin)
                events.append(Dropoff(self.timestamp + travel_time,
                                      self.rider, self.driver))
            else:
                if self.rider.status == CANCELLED:
                    events.append(
                        DriverRequest(self.timestamp, self.driver))
            return events
        else:
            return []


class Dropoff(Event):
    """A dropoff event let driver dropoff rider.

    === Attributes ===
    driver: A driver
    rider: A rider
    """
    rider: Rider
    driver: Driver

    def __init__(self, timestamp: int, rider: Rider, driver: Driver) -> None:
        """
        Initialize a dropoff event.
        """
        super().__init__(timestamp)
        self.driver = driver
        self.rider = rider

    def __str__(self) -> str:
        """Return a string representation of this event.
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> dropoff_1 = Dropoff(event_1.timestamp, Peter, David)
        >>> str(dropoff_1)
        '7 -- David: Dropoff Peter'
        """
        return f"{self.timestamp} -- {self.driver}: Dropoff {self.rider}"

    def do(self, dispatcher: Dispatcher, monitor: Monitor) -> List[Event]:
        """Change driver's location to rider's destination and
        leaves the rider satisfied.

        @type self: Dropoff
        @type dispatcher: Dispatcher
        @type monitor: Monitor
        @rtype: list[Event]
        >>> event_1 = Event(7)
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> dropoff_1 = Dropoff(event_1.timestamp, Peter, David)
        >>> dispatcher_1 = Dispatcher()
        >>> monitor_1 = Monitor()
        >>> isinstance(dropoff_1.do(dispatcher_1, monitor_1)[0], DriverRequest)
        True
        """
        self.driver.end_ride()
        events = [DriverRequest(self.timestamp, self.driver)]
        monitor.notify(self.timestamp, DRIVER, DROPOFF,
                       self.driver.id, self.driver.location)
        return events


# def create_event_list(filename: str) -> List[Event]:
#     """Return a list of Events based on raw list of events in <filename>.
#
#     Precondition: the file stored at <filename> is in the format specified
#     by the assignment handout.
#
#     filename: The name of a file that contains the list of events.
#     """
#     events = []
#     with open(filename, "r") as file:
#         for line in file:
#             line = line.strip()
#
#             if not line or line.startswith("#"):
#
#                 # Skip lines that are blank or start with #.
#                 continue
#
#             # Create a list of words in the line, e.g.
#             # ['10', 'RiderRequest', 'Cerise', '4,2', '1,5', '15'].
#             # Note that these are strings, and you'll need to convert some
#             # of them to a different type.
#             tokens = line.split()
#             timestamp = int(tokens[0])
#             event_type = tokens[1]
#             if event_type == "DriverRequest":
#                 driver_id = tokens[2]
#                 location = deserialize_location(tokens[3])
#                 speed = int(tokens[4])
#                 driver = Driver(driver_id, location, speed)
#                 event = DriverRequest(timestamp, driver)
#                 events.append(event)
#             elif event_type == "RiderRequest":
#                 rider_id = tokens[2]
#                 origin = deserialize_location(tokens[3])
#                 destination = deserialize_location(tokens[4])
#                 patience = int(tokens[5])
#                 rider = Rider(rider_id, origin, destination, patience)
#                 event = RiderRequest(timestamp, rider)
#                 events.append(event)
#     return events

def _create_driver_request_event(tokens: List[str],
                                 timestamp: int) -> DriverRequest:
    """Create a DriverRequest event from the given tokens and timestamp.

    tokens: The list of strings representing the event attributes.
    timestamp: The timestamp of the event.
    """
    driver_id = tokens[2]
    location = deserialize_location(tokens[3])
    speed = int(tokens[4])
    driver = Driver(driver_id, location, speed)
    return DriverRequest(timestamp, driver)


def _create_rider_request_event(tokens: List[str],
                                timestamp: int) -> RiderRequest:
    """Create a RiderRequest event from the given tokens and timestamp.

    tokens: The list of strings representing the event attributes.
    timestamp: The timestamp of the event.
    """
    rider_id = tokens[2]
    origin = deserialize_location(tokens[3])
    destination = deserialize_location(tokens[4])
    patience = int(tokens[5])
    rider = Rider(rider_id, origin, destination, patience)
    return RiderRequest(timestamp, rider)


def create_event_list(filename: str) -> List[Event]:
    """Return a list of Events based on raw list of events in <filename>.

    Precondition: the file stored at <filename> is in the format specified
    by the assignment handout.

    filename: The name of a file that contains the list of events.
    """
    events = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                # Skip lines that are blank or start with #.
                continue

            # Create a list of words in the line.
            tokens = line.split()
            timestamp = int(tokens[0])
            event_type = tokens[1]

            if event_type == "DriverRequest":
                event = _create_driver_request_event(tokens, timestamp)
            elif event_type == "RiderRequest":
                event = _create_rider_request_event(tokens, timestamp)
            else:
                continue

            events.append(event)
    return events


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(
        config={
            'allowed-io': ['create_event_list'],
            'extra-imports': ['rider', 'dispatcher', 'driver',
                              'location', 'monitor']})
