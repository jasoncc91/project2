from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtGui import QPixmap
from gui import *
from television import *


class Remote(QtWidgets.QMainWindow, Ui_MainWindow):
    """ties television and gui together"""
    # https://doc.qt.io/qtforpython-6/tutorials/basictutorial/uifiles.html
    # https://doc.qt.io/qtforpython-6/tutorials/basictutorial/signals_and_slots.html#tutorial-signals-and-slots
    def __init__(self)->None:
        """Initializes Remote"""
        super().__init__()
        self.setupUi(self)

        #Television
        self.tv: Television = Television()

        #Channels
        self.channel_display = {}
        self._load_channel_screen()

        #Sliders and buttons
        self._setup_volume_slider()
        self._connect_buttons()


        #Keeps everything updated
        self._update_all()

    def _tv_on(self)->bool:
        """Return True if the tv is on"""
        return self.tv._Television__status

    def _get_channel(self)->int:
        """Return the channel"""
        return self.tv._Television__channel

    def _get_volume(self)->int:
        """Return the volume"""
        return self.tv._Television__volume


    def _load_channel_screen(self)-> None:
        """Loads the picture of the screen"""
        #https://www.youtube.com/watch?v=D0iCHFXHb_g used as guideline
        #https://www.youtube.com/watch?v=PtneQf1pXk4 used as guideline
        try:
            self.channel_display = {
                1: QPixmap("channel_logos/channel1.png"),
                2: QPixmap("channel_logos/channel2.png"),
                3: QPixmap("channel_logos/channel3.png")
            }
        except Exception as error:
            print(f"Error with channel screen: {error}")


    def _setup_volume_slider(self) -> None:
            """Combines the slider to the tv"""
            try:
                self.slider_volume.setMinimum(Television.MIN_VOLUME)
                self.slider_volume.setMaximum(Television.MAX_VOLUME)
                self.slider_volume.setTickInterval(1)
                self.slider_volume.setValue(self._get_volume())
                self.slider_volume.valueChanged.connect(self._slider_volume_adjust)
            except Exception as error:
                print(f"Error with slider: {error}")

    def _connect_buttons(self) -> None:
        """Connects the buttons"""
        # Received help from Professor Alfredo
        try:
            self.power_button.clicked.connect(self._power_button)
            self.mute_button.clicked.connect(self._mute_button)
            self.channel_up.clicked.connect(self._channel_up_button)
            self.channel_down.clicked.connect(self._channel_down_button)
            self.volume_down.clicked.connect(self._volume_down_button)
            self.volume_up.clicked.connect(self._volume_up_button)
        except Exception as error:
            print(f"Error with buttons: {error}")

    def _update_all(self) -> None:
        """Updates the tv, channel and volume"""
        try:
            self._update_screen()
            self._update_volume_slider()
            self._update_buttons()
        except Exception as error:
            print(f"Error with update: {error}")

    def _update_screen(self) -> None:
        """Updates the screen"""
        # Received help from Professor Alfredo
        # https://doc.qt.io/qtforpython-6/tutorials/index.html
        try:
            screen = self.label

            if not self._tv_on():
                screen.clear()
                screen.setPixmap(QtGui.QPixmap())
                screen.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
                screen.setStyleSheet("background-color: black; color: white")
                screen.setText("TV OFF")
                return

            channel = self._get_channel()
            pixmap = self.channel_display.get(channel)

            #Had assistance with Professor Alfredo
            #https://doc.qt.io/archives/qt-6.2/qtwidgets-widgets-imageviewer-example.html
            if pixmap is not None and not pixmap.isNull():
                screen.setStyleSheet("")
                screen.setText("")
                screen.setPixmap(pixmap)
                screen.setScaledContents(True)
            else:
                screen.clear()
                screen.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
                screen.setStyleSheet("background-color: blue; color: white")
                screen.setText(f"Channel {channel}")
        except Exception as error:
            print(f"Error with channel images: {error}")

    def _update_volume_slider(self) -> None:
        """Updates the volume slider"""
        # Received help from Professor Alfredo
        # https://doc.qt.io/qtforpython-6/tutorials/index.html
        try:
            self.slider_volume.blockSignals(True)
            self.slider_volume.setValue(self._get_volume())
            self.slider_volume.blockSignals(False)
        except Exception as error:
            print(f"Error with slider: {error}")

    def _update_buttons(self) -> None:
        """Updates the buttons"""
        try:
            muted = self.tv._Television__muted
            for widget in (
                self.channel_up,
                self.channel_down,
                self.mute_button,
                self.volume_up,
                self.volume_down,
            ):
                widget.setEnabled(True)
                #Moved this out of the group and added True and not muted
            self.slider_volume.setEnabled(not muted)
        except Exception as error:
            print(f"Error with buttons: {error}")

    def _power_button(self) -> None:
        """Power button clicking function"""
        try:
            self.tv.power()
            self._update_all()
        except Exception as error:
            print(f"Error with power button: {error}")

    def _mute_button(self) -> None:
        """Mute button clicking function"""
        try:
            self.tv.mute()
            self._update_all()
        except Exception as error:
            print(f"Error with mute button: {error}")

    def _channel_up_button(self) -> None:
        """Channel up button clicking function"""
        try:
            self.tv.channel_up()
            self._update_screen()
        except Exception as error:
            print(f"Error with channel_up button: {error}")

    def _channel_down_button(self) -> None:
        """Channel down button clicking function"""
        try:
            self.tv.channel_down()
            self._update_screen()
        except Exception as error:
            print(f"Error with channel_down button: {error}")

    def _volume_up_button(self) -> None:
        """Volume up button clicking function"""
        try:
            self.tv.volume_up()
            self._update_all()
        except Exception as error:
            print(f"Error with volume_up button: {error}")

    def _volume_down_button(self) -> None:
        """Volume down button clicking function"""
        try:
            self.tv.volume_down()
            self._update_all()
        except Exception as error:
            print(f"Error with volume_down button: {error}")

    def _slider_volume_adjust(self, volume: int) -> None:
        """Slider volume function"""
        try:
            if not self._tv_on() or self.tv._Television__muted:
                self._update_volume_slider()
                return

            while self._get_volume() < volume:
                self.tv.volume_up()
            while self._get_volume() > volume:
                self.tv.volume_down()

            self._update_all()
        except Exception as error:
            print(f"Error with slider adjuster: {error}")