import math

class Point:
    """
    Class representing a point on a 2D coordinate plane.
    """
    def __init__(self, coords: tuple = (0, 0)) -> None:
        """
        Initializes the point with the given coordinates.
        Args:
            coords (tuple): A tuple containing two coordinates (x, y). Defaults to (0, 0).
        Returns:
            None
        """
        self.x = coords[0]
        self.y = coords[1]

    def get_x(self) -> int | float:
        """
        Gets the x coordinate.
        Args:
            None
        Returns:
            int | float: The value of the x coordinate.
        """
        return self.x

    def get_y(self) -> int | float:
        """
        Gets the y coordinate.
        Args:
            None
        Returns:
            int | float: The value of the y coordinate.
        """
        return self.y

    def distance(self, other: 'Point') -> float:
        """
        Calculates the Euclidean distance between the current point and another point.
        Args:
            other (Point): The other point instance.
        Returns:
            float: The distance between the two points.
        """
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def sum(self, other: 'Point') -> 'Point':
        """
        Returns a new point whose coordinates are the sum of the coordinates.
        Args:
            other (Point): The other point instance.
        Returns:
            Point: A new Point instance with the summed coordinates.
        """
        return Point((self.x + other.x, self.y + other.y))

    def __str__(self) -> str:
        """
        Returns the string representation of the point.
        Args:
            None
        Returns:
            str: A string in the format (x; y).
        """
        return f"({self.x}; {self.y})"

    def __repr__(self) -> str:
        """
        Returns the detailed string representation of the point.
        Args:
            None
        Returns:
            str: A string in the format (x; y).
        """
        return f"({self.x}; {self.y})"