from ui.component import Component, DynamicComponent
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


def test_screen_clears_then_renders_components_in_add_order(recording_canvas):
    events = []
    screen = Screen(recording_canvas)
    screen.add(StaticItem("first", events))
    screen.add(StaticItem("second", events))

    screen.render()

    assert recording_canvas.calls == [("fill", 0)]
    assert events == [("render", "first"), ("render", "second")]


def test_screen_updates_only_dynamic_components_and_reports_changes(
    recording_canvas,
):
    events = []
    screen = Screen(recording_canvas)
    screen.add(StaticItem("static", events))
    screen.add(DynamicItem("unchanged", events))
    screen.add(DynamicItem("changed", events))

    assert screen.update(17)
    assert events == [
        ("update", "unchanged", 17),
        ("update", "changed", 17),
    ]
