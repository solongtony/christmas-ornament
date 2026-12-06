from typing import ClassVar

import pytest


class TinyFont:
    """Small horizontal, MSB-first font used to test renderer behavior."""

    _glyphs: ClassVar[dict[str, tuple[bytes, int]]] = {
        "A": (bytes((0x80, 0x40)), 2),
        "B": (bytes((0x80, 0x00)), 1),
        " ": (bytes((0x00, 0x00)), 1),
        "?": (bytes((0x40, 0x80)), 2),
    }

    @classmethod
    def get_ch(cls, character):
        bitmap, width = cls._glyphs.get(character, cls._glyphs["?"])
        return bitmap, 2, width

    @staticmethod
    def height():
        return 2

    @staticmethod
    def baseline():
        return 2

    @staticmethod
    def max_width():
        return 2

    @staticmethod
    def min_ch():
        return 32

    @staticmethod
    def max_ch():
        return 126


class RecordingCanvas:
    def __init__(self):
        self.calls = []

    def fill(self, color):
        self.calls.append(("fill", color))

    def pixel(self, x, y, color):
        self.calls.append(("pixel", x, y, color))

    def line(self, x1, y1, x2, y2, color):
        self.calls.append(("line", x1, y1, x2, y2, color))

    def rect(self, x, y, width, height, color, fill=True):
        self.calls.append(("rect", x, y, width, height, color, fill))

    def text(self, text, x, y, font=None, color=1, align="left"):
        self.calls.append(("text", text, x, y, font, color, align))

    def present(self):
        self.calls.append(("present",))


@pytest.fixture
def tiny_font():
    return TinyFont


@pytest.fixture
def recording_canvas():
    return RecordingCanvas()
