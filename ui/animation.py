from ui.component import Component, DynamicComponent


class Move:
    """Move a component between Canvas offsets over time."""

    def __init__(
        self,
        from_x=0,
        from_y=0,
        to_x=0,
        to_y=0,
        duration_ms=1000,
        delay_ms=0,
        easing="linear",
        repeat=False,
        alternate=False,
    ):
        if duration_ms <= 0:
            raise ValueError("duration_ms must be positive")
        if delay_ms < 0:
            raise ValueError("delay_ms cannot be negative")
        if easing not in ("linear", "ease_in", "ease_out", "ease_in_out"):
            raise ValueError("unsupported easing")

        self.from_x = from_x
        self.from_y = from_y
        self.to_x = to_x
        self.to_y = to_y
        self.duration_ms = duration_ms
        self.delay_ms = delay_ms
        self.easing = easing
        self.repeat = repeat
        self.alternate = alternate
        self.elapsed_ms = 0
        self.x, self.y = from_x, from_y
        self.finished = False

    def _progress(self):
        active_ms = self.elapsed_ms - self.delay_ms
        if active_ms <= 0:
            return 0
        if self.repeat:
            cycle, remainder = divmod(active_ms, self.duration_ms)
            progress = remainder / self.duration_ms
            if self.alternate and cycle % 2:
                progress = 1 - progress
        else:
            if active_ms >= self.duration_ms:
                self.finished = True
                return 1
            progress = active_ms / self.duration_ms

        if self.easing == "ease_in":
            progress *= progress
        elif self.easing == "ease_out":
            progress = 1 - (1 - progress) * (1 - progress)
        elif self.easing == "ease_in_out":
            if progress < 0.5:
                progress = 2 * progress * progress
            else:
                progress = 1 - ((-2 * progress + 2) ** 2) / 2
        return progress

    def update(self, elapsed_ms):
        old_x, old_y = self.x, self.y
        self.elapsed_ms += elapsed_ms
        progress = self._progress()
        self.x = self.from_x + (self.to_x - self.from_x) * progress
        self.y = self.from_y + (self.to_y - self.from_y) * progress
        return old_x != self.x or old_y != self.y


class _TranslatedCanvas:
    """Apply a component's animation offset to its Canvas operations."""

    def __init__(self, canvas, x, y):
        self._canvas = canvas
        self._x = round(x)
        self._y = round(y)

    def fill(self, color):
        self._canvas.fill(color)

    def pixel(self, x, y, color):
        self._canvas.pixel(x + self._x, y + self._y, color)

    def line(self, x1, y1, x2, y2, color):
        self._canvas.line(
            x1 + self._x,
            y1 + self._y,
            x2 + self._x,
            y2 + self._y,
            color,
        )

    def rect(self, x, y, width, height, color, fill=True):
        self._canvas.rect(x + self._x, y + self._y, width, height, color, fill)

    def text(self, text, x, y, font=None, color=1, align="left"):
        self._canvas.text(
            text,
            x + self._x,
            y + self._y,
            font=font,
            color=color,
            align=align,
        )

    def present(self):
        self._canvas.present()


class AnimatedComponent(DynamicComponent):
    """Animate any component by translating its Canvas operations."""

    def __init__(self, component, animation):
        if not isinstance(component, Component):
            raise TypeError("component must implement Component")
        self.component = component
        self.animation = animation

    def update(self, elapsed_ms):
        changed = self.animation.update(elapsed_ms)
        if isinstance(self.component, DynamicComponent) and self.component.update(
            elapsed_ms
        ):
            changed = True
        return changed

    def render(self, canvas):
        translated = _TranslatedCanvas(canvas, self.animation.x, self.animation.y)
        self.component.render(translated)
