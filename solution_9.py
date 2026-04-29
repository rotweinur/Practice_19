class StrandsDNA:
    """
    Class for storing and processing DNA strands.
    """
    def __init__(self) -> None:
        """
        Initializes an empty list for DNA strands.
        Args:
            None
        Returns:
            None
        """
        self.all_strands = []

    def add_strands(self, strands: str) -> None:
        """
        Adds DNA strands from the given string to the total list.
        Args:
            strands (str): A string of DNA strands separated by spaces.
        Returns:
            None
        """
        self.all_strands.extend(strands.split())

    def get_max_strands(self) -> str:
        """
        Returns a string of unique maximum length strands in lexicographical order.
        Args:
            None
        Returns:
            str: A string of maximum length strands separated by spaces.
        """
        if not self.all_strands:
            return ""
        max_len = max(len(s) for s in self.all_strands)
        longest = [s for s in self.all_strands if len(s) == max_len]
        unique_longest = sorted(list(set(longest)))
        return " ".join(unique_longest)

    def __str__(self) -> str:
        """
        Returns the string representation of all stored strands.
        Args:
            None
        Returns:
            str: A space-separated string of all DNA strands.
        """
        return " ".join(self.all_strands)