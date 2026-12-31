<div align="center">

# overTuretai

### AI-powered pan-tilt camera tracking for Raspberry Pi

Real-time face and vehicle detection with smooth camera tracking, powered by Python, OpenCV, and PCA9685 servo control.

**Topics:** `raspberry-pi` · `opencv` · `computer-vision` · `python` · `pca9685` · `pan-tilt` · `face-detection` · `vehicle-detection` · `object-tracking`

[![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%203-C51A4A?style=for-the-badge&logo=raspberrypi&logoColor=white)](https://www.raspberrypi.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Camera](https://img.shields.io/badge/Camera-720p-green?style=for-the-badge&logo=logitech&logoColor=white)](#)
[![License](https://img.shields.io/badge/License-TBD-orange?style=for-the-badge)](#)

[Quick Start](#quick-start) · [Architecture](#architecture) · [Configuration](#configuration) · [Safety](#safety)

</div>

---

## About the Project

**overTuretai** turns a Raspberry Pi into an intelligent pan-tilt camera tracking platform.

The system captures a video stream from a Logitech USB camera, analyzes each frame, selects a target, and smoothly moves the camera toward it.

> **Goal:** reliable face and vehicle detection with low resource usage on Raspberry Pi 3.

## Features

<table>
<tr>
<td width="50%">

### Computer Vision

- Face detection
- Vehicle detection
- Automatic target selection
- Support for additional detection models

</td>
<td width="50%">

### Mechanical Control

- Pan movement on the X axis
- Tilt movement on the Y axis
- Smooth proportional control
- Angle limits and dead-zone control

</td>
</tr>
<tr>
<td>

### Reliability

- Automatic stop when the frame is lost
- Safe shutdown on process exit
- Servo movement speed limits
- YAML-based configuration

</td>
<td>

### Development

- `dry-run` mode
- Servo hardware abstraction
- Modular unit testing
- Python 3.9+ compatibility

</td>
</tr>
</table>

## Architecture

```mermaid
flowchart LR
    CAM["Logitech 720p USB"] --> CV["OpenCV + AI Detection"]
    CV --> TC["Target Selector"]
    TC --> CTRL["Tracking Controller"]
    CTRL --> PCA["PCA9685 PWM"]
    PCA --> PAN["Pan Servo"]
    PCA --> TILT["Tilt Servo"]

    style CAM fill:#111827,stroke:#38bdf8,color:#fff
    style CV fill:#111827,stroke:#a78bfa,color:#fff
    style TC fill:#111827,stroke:#34d399,color:#fff
    style CTRL fill:#111827,stroke:#fb7185,color:#fff
    style PCA fill:#111827,stroke:#fbbf24,color:#fff
```

```text
Camera ──> Detection ──> Offset Calculation ──> Angle Limits ──> PCA9685
  │                                     │
  │                                     └──> Pan + Tilt
  └──> Frame Lost ──> Emergency Stop
```

## Hardware Platform

| Component | Specification |
|---|---|
| SBC | Raspberry Pi 3 |
| OS | Raspberry Pi OS Lite 32-bit |
| Camera | Logitech USB Camera, 720p |
| PWM Controller | Adafruit PCA9685 |
| Interface | I2C, address `0x40` |
| Actuators | 2 standard hobby servos |
| PWM Frequency | `50 Hz` |

## Quick Start

### 1. Prepare the Raspberry Pi

```bash
sudo apt update
sudo apt install -y python3-pip python3-opencv i2c-tools
sudo raspi-config
```

Enable **Interface Options → I2C**.

### 2. Check PCA9685

```bash
sudo i2cdetect -y 1
```

Expected controller address: `0x40`.

### 3. Install the Project

```bash
git clone https://github.com/u2kdev/overturetai.git
cd overturetai
python3 -m pip install -e .
python3 -m pip install adafruit-circuitpython-pca9685 adafruit-circuitpython-servokit
```

### 4. Start Dry-Run Mode

```bash
python3 -m overturetai.app --dry-run
```

Dry-run mode does not send commands to physical servos.

### 5. Run the Application

```bash
python3 -m overturetai.app --config config/default.yaml
```

## Configuration

Main settings are stored in [`config/default.yaml`](config/default.yaml):

```yaml
camera:
  device: 0
  width: 640
  height: 480
  fps: 15

tracking:
  pan_channel: 0
  tilt_channel: 1
  pan_range: [30, 150]
  tilt_range: [30, 150]
  pan_gain: 0.12
  tilt_gain: 0.12
  dead_zone: 10
  max_step: 5
```

### Recommended Starting Profile

| Parameter | Value |
|---|---:|
| Resolution | `640×480` |
| Frame rate | Up to `15 FPS` |
| Pan range | `30°–150°` |
| Tilt range | `30°–150°` |
| Maximum movement step | `5°` |
| Dead zone | `10 px` |

## Run Tests

```bash
python3 -m pip install pytest
python3 -m pytest -q
```

```text
3 passed
```

## Safety

- Do not use this system to control weapons or hazardous devices.
- Disconnect servo power before mechanical adjustment.
- Prevent servos from reaching their mechanical limits.
- Always configure software angle limits.
- Use a separate power supply for the servos.
- Securely connect the servo power ground to the PCA9685 and Raspberry Pi.

When the frame is lost or an application error occurs, the system enters a safe stop state.

## Roadmap

- [ ] Add face and vehicle detectors
- [ ] Implement prioritized target selection
- [ ] Optimize processing for Raspberry Pi 3
- [ ] Add a web interface with live preview
- [ ] Add an event log
- [ ] Add a systemd service for automatic startup
- [ ] Add profiles for multiple camera resolutions
- [ ] Add CI testing

## Project Structure

```text
overTuretai/
├── config/
│   └── default.yaml
├── docs/
│   └── superpowers/specs/
├── src/
│   └── overturetai/
│       ├── app.py
│       ├── servo.py
│       └── tracking.py
├── tests/
│   └── test_tracking.py
├── pyproject.toml
└── README.md
```

## Quality Assurance

- Unit tests for servo angle limits
- Tests for movement direction toward targets
- Dead-zone behavior tests
- Dry-run tests without physical I2C hardware
- Safe servo test mode

## Design and Documentation

Architecture document:

[`docs/superpowers/specs/2027-01-01-overturetai-design.md`](docs/superpowers/specs/2027-01-01-overturetai-design.md)

---

<div align="center">

**overTuretai** · Raspberry Pi · Python · Computer Vision · OpenCV

</div>
