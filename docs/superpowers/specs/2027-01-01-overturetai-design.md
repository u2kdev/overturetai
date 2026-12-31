# overTuretai — design

## Intent

Python application for a Raspberry Pi 3 with a Logitech 720p USB camera and PCA9685-controlled pan/tilt servos. It detects people and cars, tracks one target, and keeps it centered in the frame.

## Goals

- Detect human faces and vehicles.
- Track the selected target with two servos.
- Use PCA9685 over I2C.
- Run safely on Raspberry Pi OS Lite.
- Support a dry-run mode on development computers.
- Provide configuration, tests, logs, and setup instructions.

## Non-goals

- Facial identity recognition.
- Weapon activation or remote targeting.
- Fully autonomous navigation.

## Anti-goals

- Tracking by camera movement outside configured angle limits.
- Continued servo motion after camera loss or application exception.

## Constraints

- Raspberry Pi 3 has limited CPU performance.
- Initial target is 640x480 video.
- PCA9685 should expose a hardware abstraction interface.
- Default model: OpenCV Haar face detection plus MobileNet-SSD vehicles. Optional YOLO models may be added later.

## Architecture

- `src/overturetai/config.py`: YAML or environment-backed configuration.
- `src/overturetai/servo.py`: abstract servo interface and PCA9685 implementation.
- `src/overturetai/tracking.py`: center error and proportional pan/tilt control.
- `src/overturetai/detection.py`: model adapter and target selection.
- `src/overturetai/app.py`: camera loop and emergency-stop behavior.
- `tests/`: behavior tests for angles, tracking, and configuration.

## Safety

- Pan/tilt angles are clamped to configurable minimum and maximum values.
- Servo output stops on camera failure and process shutdown.
- Tracking has a dead zone and update limits.
- Hardware control is disabled unless explicitly enabled.

## Approaches

1. Full OpenCV implementation: low cost and predictable, but weaker vehicle detection.
2. PyTorch/YOLO: stronger detection, but potentially too slow on Raspberry Pi 3.
3. Chosen: OpenCV plus OpenVINO/TFLite-compatible lightweight models where available; Haar fallback for faces and an optional lightweight vehicle detector.
