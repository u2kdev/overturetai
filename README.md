# overTuretai

AI-assisted pan/tilt camera tracking for Raspberry Pi 3, Logitech 720p USB camera, and PCA9685.

## Hardware

- Raspberry Pi 3
- Raspberry Pi OS Lite 32-bit
- Logitech USB camera with 720p support
- PCA9685 16-channel PWM board
- Two standard hobby servos

## Safety

This software is intended only for camera tracking. It does not fire or control weapons. Always disconnect the servo power supply while installing or adjusting hardware. Servo motion is range-limited and stops on camera failure or process shutdown.

## Installation on Raspberry Pi

```bash
sudo apt update
sudo apt install -y python3-pip python3-opencv i2c-tools
sudo raspi-config  # Enable I2C
sudo i2cdetect -y 1
python3 -m pip install -e .
```

Install optional hardware dependency:

```bash
python3 -m pip install adafruit-circuitpython-pca9685 adafruit-circuitpython-servokit
```

## Run

```bash
python3 -m overturetai.app --config config/default.yaml
```

Dry-run mode requires no I2C hardware:

```bash
python3 -m overturetai.app --dry-run
```

## Tests

```bash
python3 -m pip install pytest
python3 -m pytest -q
```
