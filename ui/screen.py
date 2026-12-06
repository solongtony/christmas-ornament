"""Compatibility class for views using the former Screen API."""

from ui.scene import Scene


class Screen(Scene):
    def __init__(self, canvas):
        super().__init__()
        self.canvas = canvas

    def render(self, canvas=None):
        if canvas is None:
            canvas = self.canvas
            canvas.fill(0)
        super().render(canvas)
