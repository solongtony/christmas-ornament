from ui.border import AnimatedInsetBorder
from ui.component import DynamicComponent
from ui.screen import Screen


class OrnamentScreen(Screen):
    """The physical screen is 128x64"""

    def __init__(self, canvas):
        super().__init__(canvas)
        self.canvas = canvas
        self.add(
            AnimatedInsetBorder(
                canvas,
                width=128,
                height=64,
                min_inset=0,
                max_inset=1,
                interval_ms=500,
            )
        )

    def render(self):
        # Border at 4th pixel top and bottom consumes one row of text.
        # canvas.rect(x=3, y=3, width=120, height=56, color=1, fill=False)
        super().render()

        self.canvas.text("Merry Christmas", 4, 2 * 8 + 4)
        self.canvas.text("2026", 44, 4 * 8 + 4)
        self.canvas.present()


class Ornament(DynamicComponent):
    def __init__(self, canvas):
        self.screen = OrnamentScreen(canvas)

    def update(self, elapsed_ms):
        return self.screen.update(elapsed_ms)

    def render(self):
        self.screen.render()
