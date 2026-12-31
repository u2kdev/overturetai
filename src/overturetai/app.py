"""Command-line entry point for overTuretai."""

import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="AI pan-tilt camera tracking")
    parser.add_argument("--dry-run", action="store_true", help="Disable I2C servo hardware")
    parser.add_argument("--config", default="config/default.yaml")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.dry_run:
        from .servo import DryRunServo

        servo = DryRunServo()
        servo.set_angle(0, 90)
        servo.set_angle(1, 90)
        servo.stop()
        print("Dry run completed")
        return 0

    try:
        from .servo import PCA9685Servo

        servo = PCA9685Servo(pan_channel=0, tilt_channel=1)
        servo.set_angle(0, 90)
        servo.set_angle(1, 90)
        servo.stop()
    except Exception as exc:
        print(f"Hardware start failed: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
