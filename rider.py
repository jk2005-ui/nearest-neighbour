"""
The rider module contains the Rider class. It also contains
constants that represent the status of the rider.

=== Constants ===
@type WAITING: str
    A constant used for the waiting rider status.
@type CANCELLED: str
    A constant used for the cancelled rider status.
@type SATISFIED: str
    A constant used for the satisfied rider status
"""
from location import Location

WAITING = "waiting"
CANCELLED = "cancelled"
SATISFIED = "satisfied"


class Rider:
    """
    The type that represents people who wants drivers to drive them to certain
    destination. The person has user id as identifier, the origin, the
    destination, and the patience of the person.

    === Attributes ===
    @type id: str
        The user id, which is the unique identifier
    @type origin: tuple of int
        The location of the current location of the rider
    @type destination: tuple of int
        The location that the rider wants to go
    @type patience: int
        The time rider can wait before the cancellation of the ride
    @type status: str
        The status of the rider
    """
    id: str
    patience: int
    origin: Location
    destination: Location
    status: WAITING

    def __init__(self, identifier: str, origin: Location,
                 destination: Location, patience: int) -> None:
        """Initialize a Rider.

        """
        self.id = identifier
        self.origin = origin
        self.destination = destination
        self.patience = patience
        self.status = WAITING

    def __str__(self) -> str:
        """Return a string representation.
        >>> Peter = Rider('Peter', 2, Location(2,4), Location(3,6))
        >>> str(Peter)
        'Peter'
        >>> James = Rider('James', 3, Location(4,9), Location(3,6))
        >>> str(James)
        'James'
        """
        return self.id

    def __eq__(self, other: object) -> bool:
        """Return True if self equals other, and false otherwise.
        >>> a = Rider('Peter', 2, Location(2,4), Location(3,6))
        >>> b = Rider('Peter', 2, Location(2,4), Location(3,6))
        >>> c = Rider('James', 3, Location(4,9), Location(3,6))
        >>> a == b
        True
        >>> a == c
        False
        """
        if isinstance(other, Rider) and self.id == other.id:
            return True
        return False


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(config={'extra-imports': ['location']})
