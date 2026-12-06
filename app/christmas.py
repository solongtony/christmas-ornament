"""Scenes for the Christmas portion of the ornament."""

from app.constants import (
    DISPLAY_CENTER_X,
    DISPLAY_HEIGHT,
    DISPLAY_MARGIN,
    DISPLAY_WIDTH,
)
from app.text_assets import read_lines, wrap_text
from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as garamond,
)
from graphics.fonts.generated.cormorant_garamond.regular.size_16 import (
    font as family_font,
)
from graphics.fonts.generated.lobster.size_18 import font as lobster
from ui.animation import AnimatedComponent, Move, ease_in_out, ease_out
from ui.component import DynamicComponent
from ui.scene import Scene
from ui.text import ClipText, RandomText, Text


class ChristmasMessageScene(Scene):
    """Show a random Christmas message, then scroll it upward."""

    DURATION_MS = 10000
    SCROLL_DURATION_MS = 8000
    STILL_DELAY_MS = 2000
    TEXT_START_Y = 20

    def __init__(self):
        messages = read_lines("assets/text/christmas_messages.txt")
        super().__init__(duration_ms=self.DURATION_MS)
        self.message = RandomText(
            messages,
            DISPLAY_CENTER_X,
            self.TEXT_START_Y,
            font=garamond,
            align="center",
            transform=lambda value: "\n".join(
                wrap_text(
                    value,
                    garamond,
                    max_width=DISPLAY_WIDTH - 2 * DISPLAY_MARGIN,
                )
            ),
        )
        self.add(
            AnimatedComponent(
                self.message,
                Move(
                    to_y=-80,
                    duration_ms=self.SCROLL_DURATION_MS,
                    delay_ms=self.STILL_DELAY_MS,
                    easing="linear",
                ),
            )
        )


class ChristmasFamilyScene(Scene):
    """Show the family names one at a time with alternating curved exits."""

    def __init__(self):
        family = read_lines("assets/text/family.txt")
        title_y = 6
        clip_top = title_y + lobster.height() + 1
        center_y = (clip_top + DISPLAY_HEIGHT - family_font.height() + 1) // 2 + 1
        super().__init__(duration_ms=len(family) * FamilyNameAnimation.CYCLE_MS)
        self.add(
            Text(
                "Merry Christmas",
                DISPLAY_CENTER_X,
                title_y,
                font=lobster,
                align="center",
            )
        )
        self.add(
            ClipText(
                FamilyNameAnimation(family, center_y, family_font),
                clip_top=clip_top,
            )
        )


class ChristmasTreeScene(Scene):
    """Show a dark evergreen with blinking lights and an occasional star glint."""

    DURATION_MS = 15000

    def __init__(self):
        super().__init__(duration_ms=self.DURATION_MS)
        self.tree = ChristmasTreeArt()
        self.add(self.tree)


class ChristmasTreeArt(DynamicComponent):
    """Draw the evergreen and animate its lights and topper."""

    LIGHTS = (
        (55, 20, 900, 0),
        (70, 23, 1100, 550),
        (49, 31, 1300, 0),
        (63, 34, 1000, 500),
        (78, 32, 1500, 0),
        (43, 43, 1200, 600),
        (58, 46, 900, 450),
        (72, 43, 1400, 0),
        (86, 45, 1100, 0),
    )
    SHINE_PERIOD_MS = 5000
    SHINE_DURATION_MS = 500

    def __init__(self):
        self.elapsed_ms = 0
        self.light_states = self._get_light_states()
        self.shine_progress = 0

    def update(self, elapsed_ms):
        if elapsed_ms <= 0:
            return False
        old_lights = self.light_states
        old_shine = self.shine_progress
        self.elapsed_ms += elapsed_ms
        self.light_states = self._get_light_states()
        self.shine_progress = self._get_shine_progress()
        return old_lights != self.light_states or old_shine != self.shine_progress

    def restart(self):
        self.elapsed_ms = 0
        self.light_states = self._get_light_states()
        self.shine_progress = 0

    def _get_light_states(self):
        return tuple(
            (self.elapsed_ms + phase) % period < period // 2
            for _, _, period, phase in self.LIGHTS
        )

    def _get_shine_progress(self):
        phase = (self.elapsed_ms + 1000) % self.SHINE_PERIOD_MS
        if phase >= self.SHINE_DURATION_MS:
            return 0
        midpoint = self.SHINE_DURATION_MS / 2
        return (
            phase / midpoint
            if phase <= midpoint
            else (self.SHINE_DURATION_MS - phase) / midpoint
        )

    def render(self, canvas):
        self._draw_tree(canvas)
        self._draw_star(canvas)
        for (x, y, _, _), is_on in zip(self.LIGHTS, self.light_states):
            if is_on:
                self._draw_light(canvas, x, y)
        if self.shine_progress:
            self._draw_shine(canvas)

    @staticmethod
    def _draw_tree(canvas):
        outline = (
            (64, 10),
            (52, 27),
            (60, 27),
            (44, 41),
            (53, 41),
            (34, 54),
            (94, 54),
            (75, 41),
            (84, 41),
            (68, 27),
            (76, 27),
            (64, 10),
        )
        for index in range(len(outline) - 1):
            start, end = outline[index], outline[index + 1]
            canvas.line(start[0], start[1], end[0], end[1], 1)
        canvas.line(60, 55, 60, 61, 1)
        canvas.line(68, 55, 68, 61, 1)
        canvas.line(60, 61, 68, 61, 1)

    @staticmethod
    def _draw_light(canvas, x, y):
        canvas.pixel(x, y, 1)
        canvas.pixel(x - 1, y + 1, 1)
        canvas.pixel(x + 1, y + 1, 1)

    @staticmethod
    def _draw_star(canvas):
        points = (
            (64, 1),
            (66, 5),
            (70, 5),
            (67, 8),
            (68, 12),
            (64, 10),
            (60, 12),
            (61, 8),
            (58, 5),
            (62, 5),
            (64, 1),
        )
        for index in range(len(points) - 1):
            start, end = points[index], points[index + 1]
            canvas.line(start[0], start[1], end[0], end[1], 1)

    def _draw_shine(self, canvas):
        radius = round(2 + self.shine_progress * 4)
        canvas.line(64, 6 - radius, 64, 6 + radius, 1)
        canvas.line(64 - radius, 6, 64 + radius, 6, 1)


class FamilyNameAnimation(DynamicComponent):
    """Ease each name in, hold it, then ease it out along an alternating arc."""

    ENTRY_MS = 1000
    HOLD_MS = 500
    EXIT_MS = 1500
    CYCLE_MS = ENTRY_MS + HOLD_MS + EXIT_MS
    START_Y = DISPLAY_HEIGHT + 6
    EXIT_CONTROL_X_OFFSET = 40
    EXIT_DISTANCE_X = 96
    EXIT_CONTROL_Y_OFFSET = 18
    EXIT_END_Y = -24

    def __init__(self, names, center_y, font):
        self.names = names
        self.center_y = center_y
        self.font = font
        self.restart()

    def restart(self):
        self.index = 0
        self.stage = "enter"
        self.stage_elapsed_ms = 0
        self.x = DISPLAY_CENTER_X
        self.y = self.START_Y
        self.finished = False

    def update(self, elapsed_ms):
        if self.finished or elapsed_ms <= 0:
            return False

        remaining_ms = elapsed_ms
        while remaining_ms > 0 and not self.finished:
            duration_ms = self._stage_duration()
            step_ms = min(remaining_ms, duration_ms - self.stage_elapsed_ms)
            self.stage_elapsed_ms += step_ms
            remaining_ms -= step_ms
            self._update_position()
            if self.stage_elapsed_ms >= duration_ms:
                self._advance_stage()
        return True

    def _stage_duration(self):
        if self.stage == "enter":
            return self.ENTRY_MS
        if self.stage == "hold":
            return self.HOLD_MS
        return self.EXIT_MS

    def _update_position(self):
        if self.stage == "enter":
            progress = ease_out(self.stage_elapsed_ms / self.ENTRY_MS)
            self.x = DISPLAY_CENTER_X
            self.y = self.START_Y + (self.center_y - self.START_Y) * progress
        elif self.stage == "hold":
            self.x = DISPLAY_CENTER_X
            self.y = self.center_y
        else:
            progress = ease_in_out(self.stage_elapsed_ms / self.EXIT_MS)
            direction = -1 if self.index % 2 == 0 else 1
            control_x = DISPLAY_CENTER_X + direction * self.EXIT_CONTROL_X_OFFSET
            end_x = DISPLAY_CENTER_X + direction * self.EXIT_DISTANCE_X
            start_y = self.center_y
            control_y = self.center_y - self.EXIT_CONTROL_Y_OFFSET
            end_y = self.EXIT_END_Y
            inverse = 1 - progress
            self.x = (
                inverse * inverse * DISPLAY_CENTER_X
                + 2 * inverse * progress * control_x
                + progress * progress * end_x
            )
            self.y = (
                inverse * inverse * start_y
                + 2 * inverse * progress * control_y
                + progress * progress * end_y
            )

    def _advance_stage(self):
        self.stage_elapsed_ms = 0
        if self.stage == "enter":
            self.stage = "hold"
        elif self.stage == "hold":
            self.stage = "exit"
        elif self.index + 1 < len(self.names):
            self.index += 1
            self.stage = "enter"
            self.x = DISPLAY_CENTER_X
            self.y = self.START_Y
        else:
            self.finished = True

    def render(self, canvas):
        canvas.text(
            self.names[self.index],
            round(self.x),
            round(self.y),
            font=self.font,
            align="center",
        )
