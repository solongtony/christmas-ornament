"""Scenes for the Hanukkah portion of the ornament."""

from app.text_assets import read_lines
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster
from ui.animation import AnimatedComponent, Move, Scale
from ui.drawing import Drawing
from ui.scene import Scene
from ui.text import RandomText, Text


class StarOfDavidScene(Scene):
    """Show the star, then shrink and expand it to lead into the next scene."""

    def __init__(self):
        super().__init__(duration_ms=5000)
        self.add(
            AnimatedComponent(
                Drawing(self._draw_star),
                Scale(((0, 1.0), (2000, 1.0), (2300, 0.9), (5000, 3.0))),
            )
        )

    @staticmethod
    def _draw_star(canvas):
        top = (64, 6)
        lower_left = (38, 46)
        lower_right = (90, 46)
        upper_left = (38, 18)
        upper_right = (90, 18)
        bottom = (64, 58)

        segments = (
            (top, lower_right, (82, 32)),
            (lower_right, lower_left, (56, 48)),
            (lower_left, top, (56, 16)),
            (upper_left, bottom, (46, 32)),
            (bottom, upper_right, (72, 48)),
            (upper_right, upper_left, (72, 16)),
        )
        for start, end, underpass in segments:
            StarOfDavidScene._draw_knot_segment(canvas, start, end, underpass)

    @staticmethod
    def _draw_knot_segment(canvas, start, end, underpass):
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        distance = max(abs(dx), abs(dy))
        t = ((underpass[0] - start[0]) * dx + (underpass[1] - start[1]) * dy) / (
            dx * dx + dy * dy
        )
        gap = 3 / distance
        before = max(0, t - gap)
        after = min(1, t + gap)
        before_point = (round(start[0] + dx * before), round(start[1] + dy * before))
        after_point = (round(start[0] + dx * after), round(start[1] + dy * after))
        canvas.line(start[0], start[1], before_point[0], before_point[1], 1)
        canvas.line(after_point[0], after_point[1], end[0], end[1], 1)


class HanukkahScene(Scene):
    """Show a greeting and scroll one random Hanukkah message left."""

    def __init__(self):
        messages = read_lines("assets/text/hanukkah_messages.txt")
        super().__init__(duration_ms=10000)
        self.add(Text("Happy Hanukkah!", 64, 10, font=lobster, align="center"))
        self.add(
            AnimatedComponent(
                RandomText(messages, 4, 40, font=garamond, align="left"),
                Move(
                    to_x=-260,
                    duration_ms=8000,
                    delay_ms=2000,
                    easing="linear",
                ),
            )
        )
