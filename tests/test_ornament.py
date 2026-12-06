from app.ornament import Ornament
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster


def text_calls(canvas):
    return [call for call in canvas.calls if call[0] == "text"]


def test_ornament_text_starts_centered_with_its_selected_fonts(recording_canvas):
    ornament = Ornament(recording_canvas)

    ornament.render()

    title, year = text_calls(recording_canvas)
    assert title[1:4] == ("Merry Christmas", 64, 20)
    assert title[4] is lobster
    assert title[6] == "center"
    assert year[1:4] == ("2026", 64, 40)
    assert year[4] is garamond
    assert year[6] == "center"


def test_ornament_lines_scroll_in_opposite_directions(recording_canvas):
    ornament = Ornament(recording_canvas)

    assert ornament.update(2000)
    ornament.render()
    assert [call[2] for call in text_calls(recording_canvas)] == [134, 14]

    assert ornament.update(2000)
    ornament.render()
    assert [call[2] for call in text_calls(recording_canvas)[-2:]] == [204, -36]
