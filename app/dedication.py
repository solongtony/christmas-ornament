"""Opening dedication scenes for the ornament."""

from app.constants import DISPLAY_CENTER_X, DISPLAY_HEIGHT, DISPLAY_WIDTH
from app.text_assets import read_lines
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_18 import font as lobster
from ui.animation import AnimatedComponent, Move
from ui.border import AnimatedInsetBorder
from ui.component import DynamicComponent
from ui.scene import Scene
from ui.text import Text


class DedicationDateScene(Scene):
    """Show the ornament date with the opening animated border."""

    DURATION_MS = 6000
    BORDER_INTERVAL_MS = 500
    BORDER_ACTIVE_MS = 2000
    TEXT_MOVE_DURATION_MS = 4000
    DATE_TITLE_Y = 20
    YEAR_Y = 40
    TITLE_EXIT_X = 140
    YEAR_EXIT_X = -100

    def __init__(self):
        super().__init__(duration_ms=self.DURATION_MS)
        self.add(
            AnimatedInsetBorder(
                width=DISPLAY_WIDTH,
                height=DISPLAY_HEIGHT,
                min_inset=0,
                max_inset=1,
                interval_ms=self.BORDER_INTERVAL_MS,
                active_duration_ms=self.BORDER_ACTIVE_MS,
            )
        )
        self.add(
            AnimatedComponent(
                Text(
                    "December",
                    DISPLAY_CENTER_X,
                    self.DATE_TITLE_Y,
                    font=lobster,
                    align="center",
                ),
                Move(
                    to_x=self.TITLE_EXIT_X,
                    duration_ms=self.TEXT_MOVE_DURATION_MS,
                    delay_ms=self.BORDER_ACTIVE_MS,
                    easing="ease_in_out",
                ),
            )
        )
        self.add(
            AnimatedComponent(
                Text(
                    "2026",
                    DISPLAY_CENTER_X,
                    self.YEAR_Y,
                    font=garamond,
                    align="center",
                ),
                Move(
                    to_x=self.YEAR_EXIT_X,
                    duration_ms=self.TEXT_MOVE_DURATION_MS,
                    delay_ms=self.BORDER_ACTIVE_MS,
                    easing="ease_in_out",
                ),
            )
        )


class _DedicationMessage(DynamicComponent):
    """Switch from the recipient to the sender after a short pause."""

    CHANGE_DELAY_MS = 3000
    MESSAGE_Y = 24

    def __init__(self, messages):
        if len(messages) < 2:
            raise ValueError("dedication text must have recipient and sender lines")
        self.messages = messages
        self.value = messages[0]
        self.elapsed_ms = 0
        self.changed = False

    def update(self, elapsed_ms):
        if self.changed:
            return False
        self.elapsed_ms += elapsed_ms
        if self.elapsed_ms >= self.CHANGE_DELAY_MS:
            self.value = self.messages[1]
            self.changed = True
            return True
        return False

    def render(self, canvas):
        canvas.text(
            self.value,
            DISPLAY_CENTER_X,
            self.MESSAGE_Y,
            font=lobster,
            align="center",
        )

    def restart(self):
        self.value = self.messages[0]
        self.elapsed_ms = 0
        self.changed = False


class DedicationMessageScene(Scene):
    """Show the recipient, pause, and then show the sender."""

    MESSAGE_CHANGE_MS = 3000
    DURATION_MS = 6000

    def __init__(self):
        super().__init__(duration_ms=self.DURATION_MS)
        messages = read_lines("assets/text/dedication.txt")
        self.message = _DedicationMessage(messages)
        self.add(self.message)
