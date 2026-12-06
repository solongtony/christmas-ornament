from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster
from ui.animation import AnimatedComponent, Move
from ui.border import AnimatedInsetBorder
from ui.component import DynamicComponent
from ui.screen import Screen
from ui.text import Text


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
        self.add(
            AnimatedComponent(
                Text("Merry Christmas", 64, 20, font=lobster, align="center"),
                Move(to_x=140, duration_ms=4000, easing="ease_in_out"),
            )
        )
        self.add(
            AnimatedComponent(
                Text("2026", 64, 40, font=garamond, align="center"),
                Move(to_x=-100, duration_ms=4000, easing="ease_in_out"),
            )
        )

    def render(self):
        super().render()

        self.canvas.present()


class Ornament(DynamicComponent):
    def __init__(self, canvas):
        self.screen = OrnamentScreen(canvas)

    def update(self, elapsed_ms):
        return self.screen.update(elapsed_ms)

    def render(self):
        self.screen.render()
