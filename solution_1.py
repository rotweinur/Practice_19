class Dog:
    """
    A class representing a dog.
    """
    def __init__(self, name) -> None:
        """
        Initializes a Dog object.

        Args:
            name (str): The name of the dog.

        Returns:
            None
        """
        self.name = name

    def __str__(self) -> str:
        """
        Returns a string representation of the Dog object.

        Returns:
            str: The name of the dog.
        """
        return self.name 
       
    def say(self) -> None:
        """
        Prints the phrase "Woof!".

        Returns:
            None
        """
        print('Гав!')