from ui.component import Component


class Text(Component):
    """A text element that can be wrapped in any animation component."""

    def __init__(self, text, x, y, font=None, color=1, align="left"):
        self.value = text
        self.x = x
        self.y = y
        self.font = font
        self.color = color
        self.align = align

    def render(self, canvas):
        canvas.text(
            self.value,
            self.x,
            self.y,
            font=self.font,
            color=self.color,
            align=self.align,
        )
