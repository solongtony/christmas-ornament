from ui.component import Component


class Drawing(Component):
    """A reusable Canvas drawing callback that can be animated as a unit."""

    def __init__(self, draw):
        self.draw = draw

    def render(self, canvas):
        self.draw(canvas)
