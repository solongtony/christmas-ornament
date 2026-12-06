from ui.border import AnimatedInsetBorder


def test_border_animates_for_limited_duration_then_stays_still():
    border = AnimatedInsetBorder(
        width=128,
        height=64,
        min_inset=0,
        max_inset=1,
        interval_ms=500,
        active_duration_ms=2000,
    )

    assert border.update(500)
    assert border.inset == 1
    assert border.update(500)
    assert border.inset == 0
    assert border.update(500)
    assert border.inset == 1
    assert border.update(500)
    assert border.inset == 0

    assert not border.update(500)
    assert border.inset == 0


def test_border_caps_large_update_at_active_duration():
    border = AnimatedInsetBorder(
        width=128,
        height=64,
        interval_ms=500,
        active_duration_ms=2000,
    )

    assert border.update(3000)
    assert border.active_elapsed_ms == 2000
    assert border.inset == 0
    assert not border.update(500)


def test_border_restart_restarts_its_pulse():
    border = AnimatedInsetBorder(
        width=128,
        height=64,
        interval_ms=500,
        active_duration_ms=1000,
        min_inset=0,
        max_inset=1,
    )
    border.update(1000)
    border.restart()

    assert border.inset == 0
    assert border.active_elapsed_ms == 0
    assert border.update(500)
    assert border.inset == 1
