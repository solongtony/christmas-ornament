from ui.component import Component, DynamicComponent
from ui.scene import Scene
from ui.screen import Screen


class StaticItem(Component):
    def __init__(self, name, events):
        self.name = name
        self.events = events

    def render(self, canvas):
        self.events.append(("render", self.name))


class DynamicItem(StaticItem, DynamicComponent):
    def update(self, elapsed_ms):
        self.events.append(("update", self.name, elapsed_ms))
        return self.name == "changed"


def test_scene_renders_components_in_add_order(recording_canvas):
    events = []
    scene = Scene()
    scene.add(StaticItem("first", events))
    scene.add(StaticItem("second", events))

    scene.render(recording_canvas)

    assert recording_canvas.calls == []
    assert events == [("render", "first"), ("render", "second")]


def test_scene_updates_only_dynamic_components_and_reports_changes(
    recording_canvas,
):
    events = []
    scene = Scene()
    scene.add(StaticItem("static", events))
    scene.add(DynamicItem("unchanged", events))
    scene.add(DynamicItem("changed", events))

    assert scene.update(17)
    assert events == [
        ("update", "unchanged", 17),
        ("update", "changed", 17),
    ]


def test_legacy_screen_import_still_clears_its_canvas(recording_canvas):
    screen = Screen(recording_canvas)
    events = []
    screen.add(StaticItem("legacy", events))

    screen.render()

    assert recording_canvas.calls == [("fill", 0)]
    assert events == [("render", "legacy")]
