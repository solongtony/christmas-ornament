from ui.drawing import Drawing
from ui.text import Text


def test_text_component_passes_layout_and_style_to_canvas(recording_canvas):
    font = object()
    Text("Hello", 12, 8, font=font, color=0, align="right").render(
        recording_canvas
    )

    assert recording_canvas.calls == [
        ("text", "Hello", 12, 8, font, 0, "right")
    ]


def test_drawing_calls_renderer_with_supplied_canvas(recording_canvas):
    Drawing(lambda canvas: canvas.rect(2, 3, 4, 5, 1)).render(recording_canvas)

    assert recording_canvas.calls == [("rect", 2, 3, 4, 5, 1, True)]
