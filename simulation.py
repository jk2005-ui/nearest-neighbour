"""Starting point for simulation"""

from typing import List, Dict
from container import PriorityQueue
from dispatcher import Dispatcher
from event import create_event_list, Event, DriverRequest, RiderRequest
from monitor import Monitor
from driver import Driver
from rider import Rider
from location import Location


class Simulation:
    """A simulation.

    This is the class that is responsible for setting up and running a
    simulation.

    The API is given to you: your main task is to implement the run
    method below according to its docstring.

    Of course, you may add whatever private attributes and methods you want.
    But because you should not change the interface, you may not add any public
    attributes or methods.

    This is the entry point into your program, and in particular is used for
    auto-testing purposes. This makes it ESSENTIAL that you do not change the
    interface in any way!
    """

    # === Private Attributes ===
    _events: PriorityQueue
    #     A sequence of events arranged in priority determined by the event
    #     sorting order.
    _dispatcher: Dispatcher
    #     The dispatcher associated with the simulation.
    _monitor: Monitor

    #     The monitor associated with the simulation.

    def __init__(self) -> None:
        """Initialize a Simulation.

        """
        self._events = PriorityQueue()
        self._dispatcher = Dispatcher()
        self._monitor = Monitor()

    def run(self, initial_events: List[Event]) -> Dict[str, float]:
        """Run the simulation on the list of events in <initial_events>.

        Return a dictionary containing statistics of the simulation,
        according to the specifications in the assignment handout.
         >>> event_list_1 = [RiderRequest(1, Rider('Z', Location(1,1),\
        Location(6,6), 15)), ]
        >>> event_list_1.append(DriverRequest(10, Driver('Y',\
         Location(3,3), 2)))
        >>> simulation_1 = Simulation()
        >>> d1 = simulation_1.run(event_list_1)
        >>> d2 = {'rider_wait_time': 11.0, 'driver_ride_distance': 10.0,\
        'driver_total_distance': 14.0}
        >>> d1 == d2
        True
        >>> event_list_2 = [DriverRequest(0, Driver('A', Location(1,1), 1)), \
        DriverRequest(0, Driver('B', Location(1,2), 1)),RiderRequest(0, \
        Rider('A2', Location(1,1),Location(5,5), 10)), RiderRequest(10,\
        Rider('B2', Location(4,2), Location(1,5), 15)) ]
        >>> simulation_2 = Simulation()
        >>> d3 = simulation_2.run(event_list_2)
        >>> d4 = {'driver_ride_distance': 7.0, 'driver_total_distance': 8.5,\
        'rider_wait_time': 1.5}
        >>> d3 == d4
        True
        """
        for event in initial_events:
            self._events.add(event)

        # Until there are no more events, process each event.
        while not self._events.is_empty():
            # Get the next event from the priority queue.
            current_event = self._events.remove()

            # Process the event and get any new events.
            new_events = current_event.do(self._dispatcher, self._monitor)

            # Add the new events to the event queue.
            for event in new_events:
                self._events.add(event)

        # Return the statistics collected by the monitor.
        return self._monitor.report()

        # Add all initial events to the event queue.

        # Until there are no more events, remove an event
        # from the event queue and do it. Add any returned
        # events to the event queue.

        # return self._monitor.report()


if __name__ == "__main__":
    # import python_ta
    # python_ta.check_all(
    #     config={
    #         'extra-imports': ['typing', 'container', 'dispatcher', 'event',
    #                           'monitor']})

    events = create_event_list("events.txt")
    sim = Simulation()
    final_stats = sim.run(events)
    print(final_stats)
