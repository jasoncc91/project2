class Television:
    """Television Class"""
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """Initialize Television Class"""
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL
        self.__status = False

    def channel_down(self) -> None:
        """Method to decrease the tv channel"""
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def channel_up(self) -> None:
        """Method to increase the tv channel"""
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def volume_up(self) -> None:
        """Method to increase the tv volume"""
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Method to decrease the tv volume"""
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def power(self) -> None:
        """Method to turn power on and off"""
        if self.__status:
            self.__status = False
        else:
            self.__status = True

    def mute(self) -> None:
        """Method to turn mute on and off"""
        if self.__status:
            if self.__muted:
                self.__muted = False
            else:
                self.__muted = True

    def __str__(self) -> str:
        """Method to show the tv status.
        :return: TV status"""

        if self.__muted and self.__status:
            volume_display = Television.MIN_VOLUME
        else:
            volume_display = self.__volume

        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {volume_display}'

