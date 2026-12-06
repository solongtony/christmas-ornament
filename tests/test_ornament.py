from pathlib import Path

import pytest

from app.christmas import (
    ChristmasFamilyScene,
    ChristmasMessageScene,
    ChristmasTreeArt,
    ChristmasTreeScene,
    FamilyNameAnimation,
)
from app.dedication import DedicationDateScene, DedicationMessageScene
from app.hanukkah import HanukkahScene, StarOfDavidScene
from app.ornament import Ornament
from app.text_assets import choose_message, read_lines
from graphics.font_renderer import text_width
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.cormorant_garamond.regular.size_16 import (
    font as garamond_16,
)
from graphics.fonts.generated.lobster.size_18 import font as lobster


def text_calls(canvas):
    return [call for call in canvas.calls if call[0] == "text"]


def test_dedication_date_starts_centered_with_its_selected_fonts(recording_canvas):
    scene = DedicationDateScene()
    scene.render(recording_canvas)

    title, year = text_calls(recording_canvas)
    assert title[1:4] == ("December", 64, 20)
    assert title[4] is lobster
    assert title[6] == "center"
    assert year[1:4] == ("2026", 64, 40)
    assert year[4] is garamond
    assert year[6] == "center"


def test_dedication_message_changes_from_recipient_to_sender():
    scene = DedicationMessageScene()
    recipient, sender = read_lines("assets/text/dedication.txt")

    assert scene.message.value == recipient
    assert not scene.update(2999)
    assert scene.message.value == recipient
    assert scene.update(1)
    assert scene.message.value == sender


def test_ornament_lines_scroll_in_opposite_directions(recording_canvas):
    scene = DedicationDateScene()

    for expected_inset in (1, 0, 1, 0):
        assert scene.update(500)
        scene.render(recording_canvas)
        assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [64, 64]
        assert scene.components[0].inset == expected_inset

    assert scene.update(2000)
    scene.render(recording_canvas)
    assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [134, 14]

    assert scene.update(500)
    scene.render(recording_canvas)
    assert scene.components[0].inset == 0

    assert scene.update(1000)
    scene.render(recording_canvas)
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
    assert animation.update(3700)
    assert animation.scale == 5.0


def test_ornament_contains_all_theme_scenes(recording_canvas):
    ornament = Ornament(recording_canvas)
    scene_types = {type(scene) for scene in ornament.scene_manager.scenes}
    assert scene_types == {
        DedicationDateScene,
        DedicationMessageScene,
        ChristmasMessageScene,
        ChristmasFamilyScene,
        ChristmasTreeScene,
        StarOfDavidScene,
        HanukkahScene,
    }


def test_christmas_tree_blinks_lights_and_shines_its_topper(recording_canvas):
    scene = ChristmasTreeScene()
    tree = scene.tree

    assert len(tree.light_states) == len(tree.LIGHTS)
    assert not tree.shine_progress
    scene.render(recording_canvas)
    initial_calls = list(recording_canvas.calls)

    assert tree.update(4100)
    assert tree.shine_progress > 0
    recording_canvas.calls.clear()
    scene.render(recording_canvas)
    assert recording_canvas.calls != initial_calls

    tree.restart()
    assert tree.elapsed_ms == 0
    assert tree.shine_progress == 0


def test_christmas_tree_draws_only_the_combined_outer_contour(recording_canvas):
    ChristmasTreeArt._draw_tree(recording_canvas)

    lines = [call for call in recording_canvas.calls if call[0] == "line"]
    assert ("line", 64, 10, 52, 27, 1) in lines
    assert ("line", 52, 27, 60, 27, 1) in lines
    assert ("line", 52, 27, 76, 27, 1) not in lines
    assert len(lines) == 14


def test_christmas_family_scene_lists_names_from_asset():
    scene = ChristmasFamilyScene()
    greeting, animated_family = scene.components
    family_scroll = animated_family.component

    assert greeting.value == "Merry Christmas"
    assert (
        family_scroll.names == Path("assets/text/family.txt").read_text().splitlines()
    )
    assert family_scroll.center_y == 38
    assert family_scroll.font is garamond_16
    assert animated_family.clip_top == 25


def test_family_name_enters_holds_then_exits_on_a_curve():
    scene = ChristmasFamilyScene()
    sequence = scene.components[1].component

    assert isinstance(sequence, FamilyNameAnimation)
    assert (sequence.x, sequence.y, sequence.stage) == (64, 70, "enter")
    assert sequence.update(500)
    assert sequence.y == 46
    assert sequence.update(500)
    assert (sequence.x, sequence.y, sequence.stage) == (64, 38, "hold")

    assert sequence.update(500)
    assert sequence.stage == "exit"
    assert (sequence.x, sequence.y) == (64, 38)

    assert sequence.update(750)
    assert sequence.x < 64
    assert sequence.y < 38

    assert sequence.update(750)
    assert (sequence.index, sequence.stage, sequence.x, sequence.y) == (
        1,
        "enter",
        64,
        70,
    )


def test_family_name_alternates_exit_direction_and_restarts():
    scene = ChristmasFamilyScene()
    sequence = scene.components[1].component
    sequence.update(sequence.CYCLE_MS)
    assert sequence.index == 1

    sequence.update(sequence.ENTRY_MS + sequence.HOLD_MS + sequence.EXIT_MS // 2)
    assert sequence.x > 64

    scene.restart()
    assert (sequence.index, sequence.stage, sequence.x, sequence.y) == (
        0,
        "enter",
        64,
        70,
    )


def test_christmas_family_names_are_spaced_and_clipped_below_greeting(
    recording_canvas,
):
    scene = ChristmasFamilyScene()

    scene.render(recording_canvas)

    assert ("text", "Merry Christmas", 64, 6, lobster, 1, "center") in (
        recording_canvas.calls
    )
    name_pixels = [call for call in recording_canvas.calls if call[0] == "pixel"]
    assert name_pixels
    assert min(call[2] for call in name_pixels) >= 25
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
