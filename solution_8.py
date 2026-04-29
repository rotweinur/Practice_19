class MorseMsg:
    """
    Class for decoding and handling messages encoded in Morse code.
    """
    ENG_MORSE = {'.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y', '--..': 'Z'}
    RU_MORSE = {'.-': 'А', '-...': 'Б', '.--': 'В', '--.': 'Г', '-..': 'Д', '.': 'Е', '...-': 'Ж', '--..': 'З', '..': 'И', '.---': 'Й', '-.-': 'К', '.-..': 'Л', '--': 'М', '-.': 'Н', '---': 'О', '.--.': 'П', '.-.': 'Р', '...': 'С', '-': 'Т', '..-': 'У', '..-.': 'Ф', '....': 'Х', '-.-.': 'Ц', '---.': 'Ч', '----': 'Ш', '--.-': 'Щ', '.--.-.': 'Ъ', '-.--': 'Ы', '-..-': 'Ь', '..-..': 'Э', '..--': 'Ю', '.-.-': 'Я'}
    ENG_VOWELS = "AEIOUY"
    RU_VOWELS = "АЕЁИОУЫЭЮЯ"

    def __init__(self, message: str) -> None:
        """
        Initializes the Morse code message object.
        Args:
            message (str): A string containing the encoded message.
        Returns:
            None
        """
        self.message = message
        self.symbols = message.split(' ')

    def eng_decode(self) -> str:
        """
        Decodes the message into Latin letters.
        Args:
            None
        Returns:
            str: The decoded English message.
        """
        return "".join([self.ENG_MORSE.get(sym, '') for sym in self.symbols])

    def ru_decode(self) -> str:
        """
        Decodes the message into Cyrillic letters.
        Args:
            None
        Returns:
            str: The decoded Russian message.
        """
        return "".join([self.RU_MORSE.get(sym, '') for sym in self.symbols])

    def get_vowels(self, lang: str) -> list:
        """
        Returns a list of vowels in the order they appear in the message.
        Args:
            lang (str): The language code ('ru' or 'eng').
        Returns:
            list: A list of vowel characters.
        """
        if lang == 'eng':
            decoded = self.eng_decode()
            return [char for char in decoded if char in self.ENG_VOWELS]
        elif lang == 'ru':
            decoded = self.ru_decode()
            return [char for char in decoded if char in self.RU_VOWELS]
        return []

    def get_consonants(self, lang: str) -> list:
        """
        Returns a list of consonants in the order they appear in the message.
        Args:
            lang (str): The language code ('ru' or 'eng').
        Returns:
            list: A list of consonant characters.
        """
        if lang == 'eng':
            decoded = self.eng_decode()
            return [char for char in decoded if char not in self.ENG_VOWELS and char.isalpha()]
        elif lang == 'ru':
            decoded = self.ru_decode()
            return [char for char in decoded if char not in self.RU_VOWELS and char.isalpha()]
        return []

    def __str__(self) -> str:
        """
        Returns the string representation of the encoded message.
        Args:
            None
        Returns:
            str: The original Morse code message.
        """
        return self.message