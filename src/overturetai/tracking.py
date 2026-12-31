"""Target tracking and angle control primitives."""


def clamp_angle(value: float, minimum: float, maximum: float) -> float:
    """Clamp an angle to a safe servo range."""
    return max(minimum, min(float(value), maximum))


class TrackingController:
    """Map target center offsets to clamped, rate-limited servo angles."""

    def __init__(
        self,
        frame_width: int,
        frame_height: int,
        pan_range: tuple[float, float],
        tilt_range: tuple[float, float],
        pan_gain: float = 0.12,
        tilt_gain: float = 0.12,
        dead_zone: int = 10,
        max_step: float = 5,
    ) -> None:
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.pan_range = pan_range
        self.tilt_range = tilt_range
        self.pan_gain = pan_gain
        self.tilt_gain = tilt_gain
        self.dead_zone = dead_zone
        self.max_step = max_step

    def update(
        self,
        target: tuple[int, int, int, int] | None,
        current_pan: float,
        current_tilt: float,
    ) -> tuple[float, float]:
        if target is None:
            return current_pan, current_tilt

        x, y, width, height = target
        target_x = x + width / 2
        target_y = y + height / 2
        error_x = target_x - self.frame_width / 2
        error_y = target_y - self.frame_height / 2

        pan_delta = 0.0
        tilt_delta = 0.0

        if abs(error_x) > self.dead_zone:
            pan_delta = clamp_step(error_x * self.pan_gain, self.max_step)
        if abs(error_y) > self.dead_zone:
            tilt_delta = clamp_step(error_y * self.tilt_gain, self.max_step)

        new_pan = clamp_angle(
            current_pan + pan_delta,
            self.pan_range[0],
            self.pan_range[1],
        )
        new_tilt = clamp_angle(
            current_tilt - tilt_delta,
            self.tilt_range[0],
            self.tilt_range[1],
        )
        return new_pan, new_tilt


def clamp_step(value: float, max_step: float) -> float:
    return max(-max_step, min(value, max_step))
