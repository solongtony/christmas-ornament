from ui.component import DynamicComponent


class AnimatedInsetBorder(DynamicComponent):
    def __init__(
        self, canvas, width, height, min_inset=0, max_inset=1, interval_ms=500
    ):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.min_inset = min_inset
        self.max_inset = max_inset
        self.interval_ms = interval_ms
        self.inset = min_inset
        self.elapsed_since_toggle_ms = 0

    def render(self, canvas=None):
        if canvas is None:
            canvas = self.canvas
        canvas.rect(
            x=self.inset,
            y=self.inset,
            width=self.width - 2 * self.inset,
            height=self.height - 2 * self.inset,
            color=1,
            fill=False,
        )

    def update(self, elapsed_ms):
        self.elapsed_since_toggle_ms += elapsed_ms

        if self.elapsed_since_toggle_ms >= self.interval_ms:
            self.elapsed_since_toggle_ms = 0
            self.inset = (
                self.max_inset if self.inset == self.min_inset else self.min_inset
            )
            return True

        return False
