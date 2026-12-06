import pytest

from ui.animation import (
    AnimatedComponent,
    Move,
    ease_in,
    ease_in_out,
    ease_out,
    linear,
)
from ui.drawing import Drawing


@pytest.mark.parametrize(
    ("easing_function", "expected"),
    [
        (linear, 0.25),
        (ease_in, 0.0625),
        (ease_out, 0.4375),
        (ease_in_out, 0.125),
    ],
)
def test_public_easing_functions(easing_function, expected):
    assert easing_function(0.25) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("easing", "midpoint"),
    [
        ("linear", 5),
        ("ease_in", 2.5),
        ("ease_out", 7.5),
        ("ease_in_out", 5),
    ],
)
def test_move_applies_easing_and_reaches_endpoint(easing, midpoint):
    animation = Move(to_x=10, duration_ms=100, easing=easing)

    assert animation.update(50)
    assert animation.x == pytest.approx(midpoint)
    assert animation.update(50)
    assert animation.x == 10
    assert animation.finished
    assert not animation.update(10)


def test_move_honors_delay():
    animation = Move(to_y=20, duration_ms=100, delay_ms=50)

    assert not animation.update(25)
    assert animation.y == 0
    assert animation.update(75)
    assert animation.y == 10


def test_move_can_repeat_alternating_between_endpoints():
    animation = Move(to_x=8, duration_ms=100, repeat=True, alternate=True)

    animation.update(100)
    assert animation.x == 8
    animation.update(50)
    assert animation.x == 4
    animation.update(50)
    assert animation.x == 0


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"duration_ms": 0}, "duration_ms"),
        ({"delay_ms": -1}, "delay_ms"),
        ({"easing": "bounce"}, "easing"),
    ],
)
def test_move_rejects_invalid_settings(kwargs, message):
    with pytest.raises(ValueError, match=message):
        Move(**kwargs)


def test_animated_component_translates_all_canvas_operations(recording_canvas):
    drawing = Drawing(
        lambda canvas: (
            canvas.pixel(1, 2, 1),
            canvas.line(1, 2, 3, 4, 1),
            canvas.rect(1, 2, 5, 6, 1),
            canvas.text("Hi", 1, 2, align="center"),
        )
    )
    component = AnimatedComponent(
        drawing,
        Move(from_x=2, from_y=-1, to_x=2, to_y=-1),
    )

    component.render(recording_canvas)

    assert recording_canvas.calls == [
        ("pixel", 3, 1, 1),
        ("line", 3, 1, 5, 3, 1),
        ("rect", 3, 1, 5, 6, 1, True),
        ("text", "Hi", 3, 1, None, 1, "center"),
    ]


def test_animated_component_updates_dynamic_child():
    from ui.component import DynamicComponent

    class ChangingComponent(DynamicComponent):
        def __init__(self):
            self.elapsed = 0

        def update(self, elapsed_ms):
            self.elapsed += elapsed_ms
            return True

        def render(self, canvas):
            pass

    child = ChangingComponent()
    component = AnimatedComponent(child, Move())

    assert component.update(25)
    assert child.elapsed == 25
