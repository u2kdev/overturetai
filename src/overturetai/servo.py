"""PCA9685 servo hardware abstraction."""

from abc import ABC, abstractmethod


class ServoController(ABC):
    @abstractmethod
    def set_angle(self, channel: int, angle: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        raise NotImplementedError


class DryRunServo(ServoController):
    def set_angle(self, channel: int, angle: float) -> None:
        print(f"servo channel={channel} angle={angle:.1f}")

    def stop(self) -> None:
        print("servos stopped")


class PCA9685Servo(ServoController):
    def __init__(self, pan_channel: int, tilt_channel: int, address: int = 0x40):
        try:
            import board
            import busio
            from adafruit_motor import servo
            from adafruit_pca9685 import PCA9685
        except ImportError as exc:
            raise RuntimeError(
                "Install: adafruit-circuitpython-pca9685 "
                "adafruit-circuitpython-servokit adafruit-circuitpython-motor"
            ) from exc

        i2c = busio.I2C(board.SCL, board.SDA)
        self._pca = PCA9685(i2c, address=address)
        self._pca.frequency = 50
        self._pan = servo.Servo(self._pca.channels[pan_channel])
        self._tilt = servo.Servo(self._pca.channels[tilt_channel])

    def set_angle(self, channel: int, angle: float) -> None:
        output = self._pan if channel == 0 else self._tilt
        output.angle = angle

    def stop(self) -> None:
        self._pca.deinit()
