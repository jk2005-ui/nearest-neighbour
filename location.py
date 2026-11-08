"""Locations for the simulation"""

from __future__ import annotations


# TODO: REMOVE DOCTESTS ONCE FINISHED

class Location:
    """A two-dimensional location."""
    row: int
    column: int

    def __init__(self, row: int, column: int) -> None:
        """Initialize a location.

        """
        self.row = row
        self.column = column

    def __str__(self) -> str:
        """Return a string representation.
        >>> a = Location(1, 2)
        >>> str(a)
        '(1, 2)'
        >>> b = Location(3, 4)
        >>> str(b)
        '(3, 4)'
        """
        return f'({self.row}, {self.column})'

    def __eq__(self, other: Location) -> bool:
        """
        Return True if self equals other, and false otherwise.
        """
        if self.row == other.row and self.column == other.column:
            if type(self) is type(other):
                return True
        return False


def manhattan_distance(origin: Location, destination: Location) -> int:
    """Return the Manhattan distance between the origin and the destination.
    >>> a = Location(1, 2)
    >>> b = Location(3, 4)
    >>> manhattan_distance(a, b)
    4
    >>> c = Location(2, 4)
    >>> d = Location(3, 9)
    >>> manhattan_distance(c, d)
    6
    """
    x1, x2, y1, y2 = (origin.row, destination.row,
                      origin.column, destination.column)
    return abs(x1 - x2) + abs(y1 - y2)


def deserialize_location(location_str: str) -> Location:
    """Deserialize a location.
    location_str: A location in the format 'row,col'
    >>> a = deserialize_location('2,4')
    >>> a.row
    2
    >>> a.column
    4
    >>> b = deserialize_location('3,5')
    >>> b.row
    3
    >>> b.column
    5
    """
    row_str, column_str = location_str.split(',')
    row = int(row_str)
    column = int(column_str)
    return Location(row, column)


if __name__ == '__main__':
    import python_ta

    python_ta.check_all()
