import pytest

from graphics.font_renderer import draw_text, text_width


def drawn_pixels(canvas):
    return {
        (x, y, color)
        for kind, x, y, color in canvas.calls
        if kind == "pixel"
    }


def test_text_width_uses_glyph_advances_and_widest_line(tiny_font):
    assert text_width("AB", tiny_font) == 3
    assert text_width("A\nB", tiny_font) == 2
    assert text_width("", tiny_font) == 0


@pytest.mark.parametrize(
    ("align", "expected"),
    [
        ("left", {(5, 4, 1), (6, 5, 1), (7, 4, 1)}),
        ("center", {(9, 4, 1), (10, 5, 1), (11, 4, 1)}),
        ("right", {(7, 4, 1), (8, 5, 1), (9, 4, 1)}),
    ],
)
def test_draw_text_aligns_by_advance_width(
    recording_canvas, tiny_font, align, expected
):
    draw_text(recording_canvas, "AB", 10 if align != "left" else 5, 4, tiny_font, align=align)

    assert drawn_pixels(recording_canvas) == expected


def test_multiline_text_aligns_each_line_independently(
    recording_canvas, tiny_font
):
    draw_text(recording_canvas, "A\nB", 10, 3, tiny_font, align="center")

    assert drawn_pixels(recording_canvas) == {
        (9, 3, 1),
        (10, 4, 1),
        (10, 5, 1),
    }


def test_text_uses_fallback_glyph_for_unknown_characters(
    recording_canvas, tiny_font
):
    draw_text(recording_canvas, "Z", 0, 0, tiny_font)

    assert drawn_pixels(recording_canvas) == {(1, 0, 1), (0, 1, 1)}


def test_draw_text_rejects_unknown_alignment(recording_canvas, tiny_font):
    with pytest.raises(ValueError, match="align"):
        draw_text(recording_canvas, "A", 0, 0, tiny_font, align="middle")
