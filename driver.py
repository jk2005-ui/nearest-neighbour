"""Drivers for the simulation"""
# TODO: REMOVE DOCTESTS ONCE COMPLETED

from location import Location, manhattan_distance
from rider import Rider


class Driver:
    """A driver for a ride-sharing service.

    === Attributes ===
    id: A unique identifier for the driver.
    location: The current location of the driver.
    is_idle: True if the driver is idle and False otherwise.
    """

    id: str
    location: Location
    is_idle: bool
    _speed: int
    _destination: Location or None

    def __init__(self, identifier: str, location: Location, speed: int) -> None:
        """Initialize a Driver.

        """
        self.id = identifier
        self.location = location
        self.is_idle = True
        self._speed = speed
        self._destination = None

    def __str__(self) -> str:
        """Return a string representation.
        """
        return str(self.id)

    def __eq__(self, other: object) -> bool:
        """Return True if self equals other, and false otherwise.
        >>> a = Driver('Peter', Location(2, 3), 4)
        >>> b = Driver('Peter', Location(2, 3), 4)
        >>> c = Driver('David', Location(5, 3), 2)
        >>> a == b
        True
        >>> a == c
        False
        """
        if isinstance(other, Driver) and self.id == other.id:
            return True
        return False

    def get_travel_time(self, destination: Location) -> int:
        """Return the time it will take to arrive at the destination,
        rounded to the nearest integer.

        >>> a = Driver('Peter', Location(2, 3), 4)
        >>> a.get_travel_time(Location(3, 6))
        1
        >>> b = Driver('David', Location(5, 3), 2)
        >>> b.get_travel_time(Location(1, 7))
        4
        """
        distance = manhattan_distance(self.location, destination)
        return round(distance / self._speed)

    def start_drive(self, location: Location) -> int:
        """Start driving to the location.
        Return the time that the drive will take.
        >>> a = Driver('Peter', Location(2, 3), 4)
        >>> a.is_idle
        True
        >>> a.start_drive(Location(3, 6))
        1
        >>> a.is_idle
        False
        >>> b = Driver('David', Location(5, 3), 2)
        >>> b.is_idle
        True
        >>> b.start_drive(Location(1, 7))
        4
        >>> b.is_idle
        False
        """
        self.is_idle = False
        self._destination = location
        return self.get_travel_time(location)

    def end_drive(self) -> None:
        """End the drive and arrive at the destination.

        Precondition: self.destination is not None.
        >>> a = Driver('Peter', Location(2, 3), 4)
        >>> a.start_drive(Location(3, 6))
        1
        >>> a.end_drive()
        >>> a.location == Location(3, 6)
        True
        >>> b = Driver('David', Location(5, 3), 2)
        >>> b.location == Location(5, 3)
        True
        >>> b.start_drive(Location(1, 7))
        4
        >>> b.end_drive()
        >>> b.location == Location(1, 7)
        True
        """
        self.location = self._destination
        self._destination = None
        self.is_idle = True

    def start_ride(self, rider: Rider) -> int:
        """Start a ride and return the time the ride will take.
        >>> a = Driver('Peter', Location(2, 3), 1)
        >>> a.start_ride(Rider('Tom', 10, Location(1, 2), Location(3, 4)))
        4
        >>> a.location == Location(1, 2)
        True
        >>> b = Driver('Allen', Location(1, 1), 2)
        >>> b.start_ride(Rider('Mark', 9, Location(2, 3), Location(5, 6)))
        3
        >>> b.location == Location(2, 3)
        True
        """
        self.location, self._destination = rider.origin, rider.destination
        self.is_idle = False
        travel_time = self.get_travel_time(self._destination)
        return travel_time

    def end_ride(self) -> None:
        """End the current ride, and arrive at the rider's destination.

        Precondition: The driver has a rider.
        Precondition: self.destination is not None.
        >>> a = Driver('Peter', Location(2, 3), 1)
        >>> a.start_ride(Rider('Tom', 10, Location(1, 2), Location(3, 4)))
        4
        >>> a.end_ride()
        >>> a.location == Location(3, 4)
        True
        >>> a.is_idle
        True
        >>> b = Driver('Allen', Location(1, 1), 2)
        >>> b.start_ride(Rider('Mark', 9, Location(2, 3), Location(5, 6)))
        3
        >>> b.end_ride()
        >>> b.location == Location(5, 6)
        True
        >>> b.is_idle
        True
        """
        self.location, self._destination = self._destination, None
        self.is_idle = True


if __name__ == '__main__':
    import python_ta
    python_ta.check_all(
        config={'extra-imports': ['location', 'rider']})
