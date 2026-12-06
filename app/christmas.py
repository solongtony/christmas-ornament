"""Scenes for the Christmas portion of the ornament."""

from app.text_assets import read_lines, wrap_text
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster
from ui.animation import AnimatedComponent, Move
from ui.component import DynamicComponent
from ui.scene import Scene
from ui.text import ClipText, RandomText, Text


class ChristmasMessageScene(Scene):
    """Show a random Christmas message, then scroll it upward."""

    def __init__(self):
        messages = read_lines("assets/text/christmas_messages.txt")
        super().__init__(duration_ms=10000)
        self.message = RandomText(
            messages,
            64,
            20,
            font=garamond,
            align="center",
            transform=lambda value: "\n".join(
                wrap_text(value, garamond, max_width=120)
            ),
        )
        self.add(
            AnimatedComponent(
                self.message,
                Move(
                    to_y=-80,
                    duration_ms=8000,
                    delay_ms=2000,
                    easing="linear",
                ),
            )
        )


class ChristmasFamilyScene(Scene):
    """Show each family name below the greeting, then scroll it upward."""

    def __init__(self):
        family = read_lines("assets/text/family.txt")
        clip_top = 21
        center_y = (clip_top + 64 - garamond.height() + 1) // 2
        scroll_speed = 24
        name_interval_ms = 500 + garamond.height() * 1000 // scroll_speed
        final_scroll_ms = 500 + (
            (center_y - (clip_top - garamond.height())) * 1000
            + scroll_speed
            - 1
        ) // scroll_speed
        super().__init__(
            duration_ms=(len(family) - 1) * name_interval_ms + final_scroll_ms
        )
        self.add(Text("Merry Christmas", 64, 4, font=lobster, align="center"))
        self.add(
            ClipText(
                FamilyNameScroll(family, center_y, garamond, clip_top),
                clip_top=clip_top,
            )
        )


class FamilyNameScroll(DynamicComponent):
    """Sequence centered names, holding each before scrolling it upward."""

    HOLD_MS = 500
    SCROLL_SPEED = 24

    def __init__(self, names, center_y, font, clip_top):
        self.names = names
        self.center_y = center_y
        self.font = font
        self.clip_top = clip_top
        self.items = [[names[0], center_y, 0, False]]
        self.next_index = 1
        self.finished = False

    def update(self, elapsed_ms):
        if self.finished or elapsed_ms <= 0:
            return False

        remaining_ms = elapsed_ms
        changed = True
        while remaining_ms > 0 and not self.finished:
            latest = self.items[-1]
            if not latest[3]:
                until_scroll = self.HOLD_MS - latest[2]
                step_ms = min(remaining_ms, until_scroll)
                latest[2] += step_ms
                self._move_scrolling_items(step_ms)
                remaining_ms -= step_ms
                if latest[2] >= self.HOLD_MS:
                    latest[3] = True
                continue

            if self.next_index < len(self.names):
                target_y = self.center_y - self.font.height()
            else:
                target_y = self.clip_top - self.font.height()
            distance = max(0, latest[1] - target_y)
            until_next = distance * 1000 / self.SCROLL_SPEED
            step_ms = min(remaining_ms, until_next)
            self._move_scrolling_items(step_ms)
            remaining_ms -= step_ms

            if step_ms < until_next:
                break
            if self.next_index < len(self.names):
                self.items.append(
                    [self.names[self.next_index], self.center_y, 0, False]
                )
                self.next_index += 1
            else:
                self.finished = True
        return changed

    def _move_scrolling_items(self, elapsed_ms):
        distance = self.SCROLL_SPEED * elapsed_ms / 1000
        for item in self.items:
            if item[3]:
                item[1] -= distance

    def render(self, canvas):
        for name, y, _, _ in self.items:
            canvas.text(name, 64, round(y), font=self.font, align="center")
