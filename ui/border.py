from ui.component import DynamicComponent


class AnimatedInsetBorder(DynamicComponent):
    def __init__(
        self,
        width,
        height,
        min_inset=0,
        max_inset=1,
        interval_ms=500,
        active_duration_ms=None,
    ):
        if interval_ms <= 0:
            raise ValueError("interval_ms must be positive")
        if active_duration_ms is not None and active_duration_ms <= 0:
            raise ValueError("active_duration_ms must be positive or None")
        self.width = width
        self.height = height
        self.min_inset = min_inset
        self.max_inset = max_inset
        self.interval_ms = interval_ms
        self.active_duration_ms = active_duration_ms
        self.inset = min_inset
        self.elapsed_since_toggle_ms = 0
        self.active_elapsed_ms = 0

    def render(self, canvas):
        canvas.rect(
            x=self.inset,
            y=self.inset,
            width=self.width - 2 * self.inset,
            height=self.height - 2 * self.inset,
            color=1,
            fill=False,
        )

    def update(self, elapsed_ms):
        if (
            self.active_duration_ms is not None
            and self.active_elapsed_ms >= self.active_duration_ms
        ):
            return False

        active_elapsed = elapsed_ms
        if self.active_duration_ms is not None:
            active_elapsed = min(
                elapsed_ms, self.active_duration_ms - self.active_elapsed_ms
            )
        self.active_elapsed_ms += active_elapsed
        self.elapsed_since_toggle_ms += active_elapsed

        changed = False
        while self.elapsed_since_toggle_ms >= self.interval_ms:
            self.elapsed_since_toggle_ms -= self.interval_ms
            self.inset = (
                self.max_inset if self.inset == self.min_inset else self.min_inset
            )
            changed = True

        return changed

    def restart(self):
        self.inset = self.min_inset
        self.elapsed_since_toggle_ms = 0
        self.active_elapsed_ms = 0
