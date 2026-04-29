class Game:
    """
    Class representing a basketball game, storing information about teams and the score.
    """
    def __init__(self, commands: dict) -> None:
        """
        Initializes the game object with the provided teams.
        Args:
            commands (dict): A dictionary with keys 'command1' and 'command2'.
        Returns:
            None
        """
        self.team1 = commands.get('command1', '')
        self.team2 = commands.get('command2', '')
        self.score1 = 0
        self.score2 = 0

    def ball_thrown(self, command: int, points: int) -> None:
        """
        Adds the specified number of points to the appropriate team.
        Args:
            command (int): The team number (1 or 2).
            points (int): The number of points scored.
        Returns:
            None
        """
        if command == 1:
            self.score1 += points
        elif command == 2:
            self.score2 += points

    def get_score(self) -> tuple:
        """
        Returns the current game score.
        Args:
            None
        Returns:
            tuple: A tuple containing the scores of the first and second teams.
        """
        return (self.score1, self.score2)

    def get_winner(self) -> str:
        """
        Determines the winner of the game based on the current score.
        Args:
            None
        Returns:
            str: The name of the winning team or the string 'Ничья' (Draw).
        """
        if self.score1 > self.score2:
            return self.team1
        elif self.score2 > self.score1:
            return self.team2
        else:
            return 'Ничья'