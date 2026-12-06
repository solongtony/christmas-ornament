import random

from graphics.font_renderer import draw_text
from ui.component import Component, DynamicComponent


class Text(Component):
    """A text element that can be wrapped in any animation component."""

    def __init__(self, text, x, y, font=None, color=1, align="left"):
        self.value = text
        self.x = x
        self.y = y
        self.font = font
        self.color = color
        self.align = align

    def render(self, canvas):
        canvas.text(
            self.value,
            self.x,
            self.y,
            font=self.font,
            color=self.color,
            align=self.align,
        )


class RandomText(Text):
    """Choose a message from a supplied list and choose again on restart."""

    def __init__(self, messages, *args, getrandbits=None, transform=None, **kwargs):
        if not messages:
            raise ValueError("messages must contain at least one item")
        self.messages = messages
        self.getrandbits = random.getrandbits if getrandbits is None else getrandbits
        self.transform = transform
        super().__init__(self._choose(), *args, **kwargs)

    def _choose(self):
        message = choose_random(self.messages, self.getrandbits)
        return self.transform(message) if self.transform is not None else message

    def restart(self):
        self.value = self._choose()


class ClipText(DynamicComponent):
    """Render a text component while clipping glyphs above a screen row."""

    def __init__(self, component, clip_top=0):
        if not isinstance(component, Component):
            raise TypeError("component must implement Component")
        self.component = component
        self.clip_top = clip_top

    def update(self, elapsed_ms):
        if isinstance(self.component, DynamicComponent):
            return self.component.update(elapsed_ms)
        return False

    def restart(self):
        if hasattr(self.component, "restart"):
            self.component.restart()

    def render(self, canvas):
        self.component.render(_TextClipCanvas(canvas, self.clip_top))


class _TextClipCanvas:
    def __init__(self, canvas, clip_top):
        self._canvas = canvas
        self._clip_top = clip_top

    def pixel(self, x, y, color):
        if y >= self._clip_top:
            self._canvas.pixel(x, y, color)

    def text(self, text, x, y, font=None, color=1, align="left"):
        draw_text(self, text, x, y, font, color, align)


def choose_random(items, getrandbits=None):
    """Choose uniformly using getrandbits, available across MicroPython builds."""
    if not items:
        raise ValueError("items must contain at least one item")
    if getrandbits is None:
        getrandbits = random.getrandbits

    bit_count = 16
    limit = (1 << bit_count) - ((1 << bit_count) % len(items))
    while True:
        value = getrandbits(bit_count)
        if value < limit:
            return items[value % len(items)]
