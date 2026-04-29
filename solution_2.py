class NotSleeping:
    """
    A class representing a "falling asleep" person who counts sheep.
    """
    def __init__(self, name:str, count_sheeps: int = 0) -> None:
        """
        Initializes a NotSleeping object.

        Args:
            name (str): The name of the person.
            count_sheeps (int, optional): The initial number of sheep counted. Defaults to 0.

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