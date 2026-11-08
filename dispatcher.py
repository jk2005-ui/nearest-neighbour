"""Dispatcher Events"""
from typing import Optional
from driver import Driver
from rider import Rider, CANCELLED
from location import Location


# TODO: REMOVE DOCTESTS ONCE COMPLETED
class Dispatcher:
    """A dispatcher fulfills requests from riders and drivers for a
    ride-sharing service.

    When a rider requests a driver, the dispatcher assigns a driver to the
    rider. If no driver is available, the rider is placed on a waiting
    list for the next available driver. A rider that has not yet been
    picked up by a driver may cancel their request.

    When a driver requests a rider, the dispatcher assigns a rider from
    the waiting list to the driver. If there is no rider on the waiting list
    the dispatcher does nothing. Once a driver requests a rider, the driver
    is registered with the dispatcher, and will be used to fulfill future
    rider requests.
    """
    _wait_list: list[Rider]
    _driver_list: list[Driver]

    def __init__(self) -> None:
        """Initialize a Dispatcher.
        """
        self._wait_list = []
        self._driver_list = []

    def __str__(self) -> str:
        """Return a string representation.
        """
        return f"Waiting Riders:{self._wait_list}"

    def request_driver(self, rider: Rider) -> Optional[Driver]:
        """Return a driver for the rider, or None if no driver is available.

        Add the rider to the waiting list if there is no available driver.

        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> James = Rider('James', Location(4,9), Location(3,6), 3)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> dispatcher1 = Dispatcher()
        >>> dispatcher1.request_driver(Peter)
        >>> dispatcher1.request_rider(David).id
        'Peter'
        >>> dispatcher1.request_driver(James) is None
        True
        """
        available_drivers = [d for d in self._driver_list if
                             d.is_idle]

        # If no drivers are available, add the rider to the wait-list
        if not available_drivers:
            self._wait_list.append(rider)
            return None

        # Define a function to get the travel time from a driver to the
        # rider's origin
        def _get_travel_time(driver: Driver) -> int:
            return driver.get_travel_time(rider.origin)

        # Initialize the closest driver with the first available driver
        closest_driver = available_drivers[0]
        shortest_time = _get_travel_time(closest_driver)

        # Iterate through the available drivers to find the closest one
        for driver in available_drivers[1:]:
            travel_time = _get_travel_time(driver)
            if travel_time < shortest_time:
                closest_driver = driver
                shortest_time = travel_time

        return closest_driver

    def request_rider(self, driver: Driver) -> Optional[Rider]:
        """Return a rider for the driver, or None if no rider is available.

        If this is a new driver, register the driver for future rider requests.
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> David = Driver('David', Location(5, 3), 2)
        >>> dispatcher1 = Dispatcher()
        >>> dispatcher1.request_driver(Peter)
        >>> dispatcher1.request_rider(David).id
        'Peter'
        >>> dispatcher1.request_rider(David)
        """
        # If the driver is not in the driver list, register the new driver.
        if driver not in self._driver_list:
            self._driver_list.append(driver)

        # Assign the driver to the longest-waiting rider if there are riders
        # in the wait-list
        def _assign_to_longest_rider(driver: Driver) -> Optional[Rider]:
            """
            Assigns the driver to the rider who has been waiting the
            longest in the wait-list.

            Parameters:
            - driver: The driver to assign a rider to.

            Returns:
            - The rider assigned to the driver if a rider is available,
            else None.
            """
            if self._wait_list:
                # Get and remove the rider who has been waiting the longest
                rider = self._wait_list.pop(0)

                # Start the driver's trip to pick up the rider
                driver.start_drive(rider.origin)

                return rider
            return None

        # Assign the driver to the longest-waiting rider if there are riders
        # in the waitlist
        return _assign_to_longest_rider(driver)

    def cancel_ride(self, rider: Rider) -> None:
        """Cancel the ride for rider.
        >>> Peter = Rider('Peter', Location(2,4), Location(3,6), 2)
        >>> dispatcher1 = Dispatcher()
        >>> dispatcher1.cancel_ride(Peter)
        >>> Peter.status
        'cancelled'
        """
        # Change the status to cancel
        rider.status = CANCELLED
        # Remove the rider from wait-list if the rider is in the wait-list
        if rider in self._wait_list:
            self._wait_list.remove(rider)


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(config={'extra-imports': ['typing', 'driver', 'rider']})
