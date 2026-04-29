class User:
    """
    A class representing a user with personal information.
    """
    
    def __init__(self, id: int, nick_name: str, first_name: str, last_name: str | None = None, middle_name: str | None = None, gender: str | None = None) -> None:
        """
        Initializes a User object.

        Args:
            id (int): User's unique identifier
            nick_name (str): User's nickname/login
            first_name (str): User's first name
            last_name (str | None, optional): User's last name. Defaults to None.
            middle_name (str | None, optional): User's middle name. Defaults to None.
            gender (str | None, optional): User's gender ('M' or 'F'). Defaults to None.

        Returns:
            None
        """
        self.id: int = id
        self.nick_name: str = nick_name
        self.first_name: str = first_name
        self.last_name: str | None = last_name
        self.middle_name: str | None = middle_name
        self.gender: str | None = gender

    def __str__(self) -> str:
        """
        Returns a formatted string representation of the User object.

        Returns:
            str: Formatted user information (ID, LOGIN, NAME and optionally GENDER)
        """
        parts: list[str] = []
        if self.last_name:
            parts.append(self.last_name)
        if self.first_name:
            parts.append(self.first_name)
        if self.middle_name:
            parts.append(self.middle_name)
        
        name_part: str = ' '.join(parts)
        
        if self.gender:
            return f"ID: {self.id} LOGIN: {self.nick_name} NAME: {name_part} GENDER: {self.gender}"
        return f"ID: {self.id} LOGIN: {self.nick_name} NAME: {name_part}"

    def __repr__(self) -> str:
        """
        Returns a string representation for debugging (used when printing lists).

        Returns:
            str: User's nickname/login
        """
        return self.nick_name

    def update(self, new_id: int, new_nick_name: str, new_first_name: str, new_last_name: str | None = None, new_middle_name: str | None = None, new_gender: str | None = None) -> None:
        """
        Updates user information.

        Args:
            new_id (int): New user ID
            new_nick_name (str): New nickname/login
            new_first_name (str): New first name
            new_last_name (str | None, optional): New last name. Defaults to None.
            new_middle_name (str | None, optional): New middle name. Defaults to None.
            new_gender (str | None, optional): New gender ('M' or 'F'). Defaults to None.

        Returns:
            None
        """
        self.id = new_id
        self.nick_name = new_nick_name
        self.first_name = new_first_name
        self.last_name = new_last_name
        self.middle_name = new_middle_name
        self.gender = new_gender