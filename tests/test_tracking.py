from overturetai.tracking import clamp_angle, TrackingController


def test_clamp_angle_limits():
    assert clamp_angle(-20, 30, 150) == 30
    assert clamp_angle(200, 30, 150) == 150
    assert clamp_angle(95, 30, 150) == 95


def test_controller_moves_toward_target_center():
    controller = TrackingController(
        frame_width=640,
        frame_height=480,
        pan_range=(30, 150),
        tilt_range=(30, 150),
        pan_gain=0.12,
        tilt_gain=0.12,
        dead_zone=10,
        max_step=5,
    )

    pan, tilt = controller.update((600, 240, 20, 20), 90, 90)
    assert pan == 95
    assert tilt == 90


def test_controller_respects_dead_zone():
    controller = TrackingController(
        frame_width=640,
        frame_height=480,
        pan_range=(30, 150),
        tilt_range=(30, 150),
        pan_gain=0.12,
        tilt_gain=0.12,
        dead_zone=20,
        max_step=5,
    )

    pan, tilt = controller.update((330, 250, 20, 20), 90, 90)
    assert (pan, tilt) == (90, 90)
