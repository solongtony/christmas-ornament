from ui.component import Component, DynamicComponent


def linear(progress):
    """Return progress unchanged for constant-rate motion."""
    return progress


def ease_in(progress):
    """Start slowly and accelerate toward the end of an animation."""
    return progress * progress


def ease_out(progress):
    """Start quickly and decelerate toward the end of an animation."""
    return 1 - (1 - progress) * (1 - progress)


def ease_in_out(progress):
    """Start and finish slowly, with the fastest motion near the midpoint."""
    if progress < 0.5:
        return 2 * progress * progress
    return 1 - ((-2 * progress + 2) ** 2) / 2


EASING_FUNCTIONS = {
    "linear": linear,
    "ease_in": ease_in,
    "ease_out": ease_out,
    "ease_in_out": ease_in_out,
}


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
        if easing not in EASING_FUNCTIONS:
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

        return EASING_FUNCTIONS[self.easing](progress)

    def update(self, elapsed_ms):
        old_x, old_y = self.x, self.y
        self.elapsed_ms += elapsed_ms
        progress = self._progress()
        self.x = self.from_x + (self.to_x - self.from_x) * progress
        self.y = self.from_y + (self.to_y - self.from_y) * progress
        return old_x != self.x or old_y != self.y

    def reset(self):
        self.elapsed_ms = 0
        self.x, self.y = self.from_x, self.from_y
        self.finished = False


class Scale:
    """Interpolate a component scale through ``(time_ms, scale)`` keyframes."""

    def __init__(self, keyframes):
        if len(keyframes) < 2 or keyframes[0][0] != 0:
            raise ValueError("scale keyframes must start at time zero")
        if any(time < 0 or scale <= 0 for time, scale in keyframes):
            raise ValueError("keyframe times and scales must be positive")
        for index in range(1, len(keyframes)):
            if keyframes[index - 1][0] >= keyframes[index][0]:
                raise ValueError("scale keyframe times must increase")
        self.keyframes = tuple(keyframes)
        self.duration_ms = keyframes[-1][0]
        self.elapsed_ms = 0
        self.scale = keyframes[0][1]
        self.finished = False

    def update(self, elapsed_ms):
        old_scale = self.scale
        self.elapsed_ms = min(self.duration_ms, self.elapsed_ms + elapsed_ms)
        for (start_time, start_scale), (end_time, end_scale) in zip(
            self.keyframes, self.keyframes[1:]
        ):
            if self.elapsed_ms <= end_time:
                progress = (self.elapsed_ms - start_time) / (end_time - start_time)
                self.scale = start_scale + (end_scale - start_scale) * progress
                break
        else:
            self.scale = self.keyframes[-1][1]
        self.finished = self.elapsed_ms >= self.duration_ms
        return old_scale != self.scale

    def reset(self):
        self.elapsed_ms = 0
        self.scale = self.keyframes[0][1]
        self.finished = False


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


class _ScaledCanvas:
    """Scale Canvas coordinates around the logical display center."""

    def __init__(self, canvas, scale, center_x=64, center_y=32):
        self._canvas = canvas
        self._scale = scale
        self._cx = center_x
        self._cy = center_y

    def _point(self, x, y):
        return (
            round(self._cx + (x - self._cx) * self._scale),
            round(self._cy + (y - self._cy) * self._scale),
        )

    def fill(self, color):
        self._canvas.fill(color)

    def pixel(self, x, y, color):
        x, y = self._point(x, y)
        self._canvas.pixel(x, y, color)

    def line(self, x1, y1, x2, y2, color):
        x1, y1 = self._point(x1, y1)
        x2, y2 = self._point(x2, y2)
        self._canvas.line(x1, y1, x2, y2, color)

    def rect(self, x, y, width, height, color, fill=True):
        x, y = self._point(x, y)
        self._canvas.rect(
            x, y, round(width * self._scale), round(height * self._scale), color, fill
        )

    def text(self, text, x, y, font=None, color=1, align="left"):
        x, y = self._point(x, y)
        self._canvas.text(text, x, y, font=font, color=color, align=align)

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
        if isinstance(self.animation, Move):
            canvas = _TranslatedCanvas(canvas, self.animation.x, self.animation.y)
        elif isinstance(self.animation, Scale):
            canvas = _ScaledCanvas(
                canvas,
                self.animation.scale,
                getattr(self.animation, "center_x", 64),
                getattr(self.animation, "center_y", 32),
            )
        self.component.render(canvas)

    def restart(self):
        if hasattr(self.animation, "reset"):
            self.animation.reset()
        if hasattr(self.component, "restart"):
            self.component.restart()
