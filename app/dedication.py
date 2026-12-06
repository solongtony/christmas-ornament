"""Opening dedication scenes for the ornament."""

from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster
from ui.animation import AnimatedComponent, Move
from ui.border import AnimatedInsetBorder
from ui.component import DynamicComponent
from ui.scene import Scene
from ui.text import Text


class DedicationDateScene(Scene):
    """Show the ornament date with the opening animated border."""

    def __init__(self):
        super().__init__(duration_ms=6000)
        self.add(
            AnimatedInsetBorder(
                width=128,
                height=64,
                min_inset=0,
                max_inset=1,
                interval_ms=500,
                active_duration_ms=2000,
            )
        )
        self.add(
            AnimatedComponent(
                Text("December", 64, 20, font=lobster, align="center"),
                Move(
                    to_x=140,
                    duration_ms=4000,
                    delay_ms=2000,
                    easing="ease_in_out",
                ),
            )
        )
        self.add(
            AnimatedComponent(
                Text("2026", 64, 40, font=garamond, align="center"),
                Move(
                    to_x=-100,
                    duration_ms=4000,
                    delay_ms=2000,
                    easing="ease_in_out",
                ),
            )
        )


class _DedicationMessage(DynamicComponent):
    """Switch from the recipient to the sender after a short pause."""

    def __init__(self):
        self.value = "[dedication text moved to ignored asset]"
        self.elapsed_ms = 0
        self.changed = False

    def update(self, elapsed_ms):
        if self.changed:
            return False
        self.elapsed_ms += elapsed_ms
        if self.elapsed_ms >= 3000:
            self.value = "[dedication text moved to ignored asset]"
            self.changed = True
            return True
        return False

    def render(self, canvas):
        canvas.text(self.value, 64, 24, font=lobster, align="center")

    def restart(self):
        self.value = "[dedication text moved to ignored asset]"
        self.elapsed_ms = 0
        self.changed = False


class DedicationMessageScene(Scene):
    """Show the recipient, pause, and then show the sender."""

    def __init__(self):
        super().__init__(duration_ms=6000)
        self.message = _DedicationMessage()
        self.add(self.message)
