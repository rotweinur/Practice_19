class NotSleeping:
    """
    A class representing a "falling asleep" person who counts sheep.
    """
    def __init__(self, name:str, count_sheeps: int = 0) -> None:
        """
        Initializes a NotSleeping object.

        Args:
            name (str): The name of the person.
            count_sheeps (int): The initial number of sheep counted. Defaults to 0.

        Returns:
            None
        """
        self.name = name
        self.count_sheeps = count_sheeps
       
    def add_sheep(self) -> None:
        """
        Increases the number of counted sheep by 1.

        Returns:
            None
        """
        self.count_sheeps+=1
    def lost(self) -> None:
        """
        Resets the sheep counter.

        Returns:
            None
        """
        self.count_sheeps=0
    def get_count_sheeps(self) -> int:
        """
        Returns the number of sheep counted.

        Returns: count_sheeps (int):
        The initial number of sheep counted. Defaults to 0.
            
        """
        return self.count_sheeps