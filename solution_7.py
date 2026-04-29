class TrafficLight:
    """
    Class representing a traffic light that changes its signals.
    """
    permissible_values = ['зеленый', 'желтый', 'красный']

    def __init__(self) -> None:
        """
        Initializes the traffic light with a green signal.
        Args:
            None
        Returns:
            None
        """
        self.current_signal = 'зеленый'
        self._sequence = ['зеленый', 'желтый', 'красный', 'желтый']
        self._state_index = 0

    def next_signal(self) -> None:
        """
        Switches the traffic light signal to the next one in the sequence.
        Args:
            None
        Returns:
            None
        """
        self._state_index = (self._state_index + 1) % len(self._sequence)
        self.current_signal = self._sequence[self._state_index]