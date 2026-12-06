from pathlib import Path

import pytest

from app.christmas import (
    ChristmasFamilyScene,
    ChristmasMessageScene,
    FamilyNameScroll,
)
from app.dedication import DedicationDateScene, DedicationMessageScene
from app.hanukkah import HanukkahScene, StarOfDavidScene
from app.ornament import Ornament
from app.text_assets import choose_message
from graphics.font_renderer import text_width
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster


def text_calls(canvas):
    return [call for call in canvas.calls if call[0] == "text"]


def test_dedication_date_starts_centered_with_its_selected_fonts(recording_canvas):
    ornament = Ornament(recording_canvas)

    ornament.render()

    title, year = text_calls(recording_canvas)
    assert title[1:4] == ("December", 64, 20)
    assert title[4] is lobster
    assert title[6] == "center"
    assert year[1:4] == ("2026", 64, 40)
    assert year[4] is garamond
    assert year[6] == "center"


def test_dedication_message_changes_from_recipient_to_sender():
    scene = DedicationMessageScene()

    assert scene.message.value == "[dedication text moved to ignored asset]"
    assert not scene.update(2999)
    assert scene.message.value == "[dedication text moved to ignored asset]"
    assert scene.update(1)
    assert scene.message.value == "[dedication text moved to ignored asset]"


def test_ornament_lines_scroll_in_opposite_directions(recording_canvas):
    ornament = Ornament(recording_canvas)

    for expected_inset in (1, 0, 1, 0):
        assert ornament.update(500)
        ornament.render()
        assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [64, 64]
        assert (
            ornament.scene_manager.current_scene.components[0].inset == expected_inset
        )

    assert ornament.update(2000)
    ornament.render()
    assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [134, 14]

    assert ornament.update(500)
    ornament.render()
    assert ornament.scene_manager.current_scene.components[0].inset == 0

    assert ornament.update(1000)
    ornament.render()
    assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [200, -33]


def test_star_of_david_scene_draws_full_size_then_scales_out(recording_canvas):
    scene = StarOfDavidScene()

    scene.render(recording_canvas)

    lines = recording_canvas.calls
    assert len(lines) == 12
    assert all(call[0] == "line" for call in lines)
    assert ("line", 64, 6, 79, 30, 1) in lines
    assert ("line", 83, 36, 90, 46, 1) in lines

    animation = scene.components[0].animation
    assert animation.scale == 1.0
    assert not animation.update(2000)
    assert animation.scale == 1.0
    assert animation.update(300)
    assert animation.scale == 0.9
    assert animation.update(2700)
    assert animation.scale == 3.0


def test_ornament_plays_christmas_scenes_before_hanukkah(recording_canvas):
    ornament = Ornament(recording_canvas)
    manager = ornament.scene_manager

    assert len(manager.scenes) == 6
    assert isinstance(manager.scenes[0], DedicationDateScene)
    assert isinstance(manager.scenes[1], DedicationMessageScene)
    assert isinstance(manager.scenes[2], ChristmasMessageScene)
    assert isinstance(manager.scenes[3], ChristmasFamilyScene)
    assert isinstance(manager.scenes[4], StarOfDavidScene)
    assert isinstance(manager.scenes[5], HanukkahScene)

    ornament.update(6000)
    assert manager.transition is None
    assert manager.current_scene is manager.scenes[1]

    ornament.update(6000)
    assert manager.current_scene is manager.scenes[2]

    ornament.update(10000)
    assert manager.transition is None
    assert manager.current_scene is manager.scenes[3]


def test_christmas_family_scene_lists_names_from_asset():
    scene = ChristmasFamilyScene()
    greeting, animated_family = scene.components
    family_scroll = animated_family.component

    assert greeting.value == "Merry Christmas"
    assert family_scroll.names == Path("assets/text/family.txt").read_text().splitlines()
    assert family_scroll.center_y == 37
    assert animated_family.clip_top == 21


def test_family_names_hold_then_scroll_before_the_next_name_appears():
    scene = ChristmasFamilyScene()
    sequence = scene.components[1].component

    assert isinstance(sequence, FamilyNameScroll)
    assert sequence.items == [["Cosmo", 37, 0, False]]
    assert sequence.update(500)
    assert sequence.items == [["Cosmo", 37, 500, True]]

    assert sequence.update(500)
    assert sequence.items[0][1] == 25
    assert sequence.items[1] == ["Vic", 37, 0, False]

    assert sequence.update(500)
    assert sequence.items[0][1] == 13
    assert sequence.items[1] == ["Vic", 37, 500, True]


def test_christmas_family_names_are_spaced_and_clipped_below_greeting(
    recording_canvas,
):
    scene = ChristmasFamilyScene()

    scene.render(recording_canvas)

    assert ("text", "Merry Christmas", 64, 4, lobster, 1, "center") in (
        recording_canvas.calls
    )
    name_pixels = [call for call in recording_canvas.calls if call[0] == "pixel"]
    assert name_pixels
    assert min(call[2] for call in name_pixels) >= 21
    family_names = scene.components[1].component.names
    assert family_names[0] == "Cosmo"


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        (
            "assets/text/christmas_messages.txt",
            "The magic of Christmas is being together.",
        ),
        ("assets/text/hanukkah_messages.txt", "May His light shine in our hearts."),
    ],
)
def test_choose_message_selects_a_file_line(filename, expected):
    assert choose_message(filename, getrandbits=lambda _: 2) == expected


def test_choose_message_rejects_files_without_messages(tmp_path):
    empty_file = tmp_path / "empty.txt"
    empty_file.write_text("\n  \n")

    with pytest.raises(ValueError, match="non-empty line"):
        choose_message(str(empty_file), getrandbits=lambda _: 0)


def test_christmas_message_scene_wraps_and_scrolls_up():
    scene = ChristmasMessageScene()
    text_component = scene.components[0].component
    animation = scene.components[0].animation

    assert (
        text_component.value.replace("\n", " ")
        in Path("assets/text/christmas_messages.txt").read_text()
    )
    assert text_component.y >= 0
    assert all(
        text_width(line, garamond) <= 120 for line in text_component.value.split("\n")
    )
    assert animation.delay_ms == 2000
    assert animation.to_y < 0


def test_hanukkah_scene_keeps_greeting_still_and_scrolls_message_left():
    scene = HanukkahScene()
    greeting, animated_message = scene.components

    assert greeting.value == "Happy Hanukkah!"
    assert (
        animated_message.component.value
        in Path("assets/text/hanukkah_messages.txt").read_text()
    )
    assert animated_message.component.align == "left"
    assert animated_message.component.x == 4
    assert animated_message.animation.delay_ms == 2000
    assert animated_message.animation.to_x < 0
