import pytest

from ui.animation import AnimatedComponent, Move
from ui.component import Component, DynamicComponent
from ui.scene import Scene
from ui.scene_manager import SceneManager
from ui.text import Text
from ui.transition import CoverReveal


class NamedScene(Scene):
    def __init__(self, name, events):
        super().__init__()
        self.add(NamedComponent(name, events))


class NamedComponent(Component):
    def __init__(self, name, events):
        self.name = name
        self.events = events

    def render(self, canvas):
        self.events.append(("scene", self.name))


def test_scene_manager_renders_active_scene_and_presents(recording_canvas):
    events = []
    scene = NamedScene("first", events)
    manager = SceneManager(recording_canvas, scene)

    manager.render()

    assert recording_canvas.calls == [("fill", 0), ("present",)]
    assert events == [("scene", "first")]


def test_show_without_transition_switches_immediately(recording_canvas):
    events = []
    first = NamedScene("first", events)
    second = NamedScene("second", events)
    manager = SceneManager(recording_canvas, first)

    manager.show(second)
    manager.render()

    assert manager.current_scene is second
    assert events == [("scene", "second")]


def test_cover_reveal_covers_old_then_reveals_new_scene(recording_canvas):
    events = []
    first = NamedScene("first", events)
    second = NamedScene("second", events)
    manager = SceneManager(recording_canvas, first)
    transition = CoverReveal(width=10, height=6, duration_ms=100)
    manager.show(second, transition)

    assert manager.update(50)
    manager.render()
    assert manager.current_scene is first
    assert events[-1] == ("scene", "first")
    assert ("rect", 0, 0, 5, 6, 0, True) in recording_canvas.calls

    assert manager.update(50)
    manager.render()
    assert manager.current_scene is second
    assert events[-1] == ("scene", "second")
    assert ("rect", 0, 0, 10, 6, 0, True) in recording_canvas.calls

    assert manager.update(50)
    manager.render()
    assert ("rect", 0, 0, 5, 6, 0, True) in recording_canvas.calls

    assert manager.update(50)
    assert manager.transition is None
    manager.render()
    assert manager.current_scene is second
    assert recording_canvas.calls[-1] == ("present",)


def test_scene_manager_rejects_overlapping_transitions(recording_canvas):
    manager = SceneManager(recording_canvas, Scene())
    manager.show(Scene(), CoverReveal(width=10, height=6))

    with pytest.raises(RuntimeError, match="already in progress"):
        manager.show(Scene(), CoverReveal(width=10, height=6))


def test_scene_manager_rejects_non_scene_values(recording_canvas):
    with pytest.raises(TypeError, match="scenes"):
        SceneManager(recording_canvas, object())

    manager = SceneManager(recording_canvas, Scene())
    with pytest.raises(TypeError, match="scene must be a Scene"):
        manager.show(object())

    with pytest.raises(TypeError, match="transition must be a Transition"):
        manager.show(Scene(), transition=object())


def test_scene_manager_freezes_scenes_during_transition(recording_canvas):
    class UpdatingScene(Scene, DynamicComponent):
        def __init__(self):
            super().__init__()
            self.elapsed = 0

        def update(self, elapsed_ms):
            self.elapsed += elapsed_ms
            return True

    first = UpdatingScene()
    second = UpdatingScene()
    manager = SceneManager(recording_canvas, first)
    manager.show(second, CoverReveal(width=10, height=6, duration_ms=50))

    manager.update(25)
    assert first.elapsed == 0
    assert second.elapsed == 0

    manager.update(25)
    assert first.elapsed == 0
    assert second.elapsed == 0


def test_scene_sequence_loops_and_restarts_each_scene(recording_canvas):
    first = Scene(duration_ms=10)
    first_animation = AnimatedComponent(Text("A", 0, 0), Move(to_x=5))
    first.add(first_animation)
    second = Scene(duration_ms=20)
    manager = SceneManager(recording_canvas, [first, second])

    manager.update(10)
    assert manager.current_scene is second
    assert first.finished

    manager.update(20)
    assert manager.current_scene is first
    assert first.elapsed_ms == 0
    assert not first.finished
    assert first_animation.animation.x == 0


def test_single_scene_loop_can_transition_and_replay(recording_canvas):
    scene = Scene(duration_ms=10)
    animated = AnimatedComponent(Text("A", 0, 0), Move(to_x=5))
    scene.add(animated)
    manager = SceneManager(
        recording_canvas,
        [scene],
        loop=True,
        transition_factory=lambda: CoverReveal(width=10, height=6, duration_ms=10),
    )

    manager.update(10)
    assert manager.transition is not None
    manager.update(10)

    assert manager.current_scene is scene
    assert manager.transition is not None
    assert scene.elapsed_ms == 0
    assert not scene.finished
    assert animated.animation.x == 0


def test_non_looping_sequence_stops_after_last_scene(recording_canvas):
    scene = Scene(duration_ms=10)
    manager = SceneManager(recording_canvas, [scene], loop=False)

    assert manager.update(10)
    assert manager.finished
    assert not manager.update(10)
    assert manager.current_scene is scene
