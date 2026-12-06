from graphics.canvas import Canvas
from graphics.fonts.generated.lobster.size_16 import font as default_font


class SSD1306Canvas(Canvas):
    def __init__(self, display):
        self.display = display

    def fill(self, color):
        self.display.fill(color)

    def pixel(self, x, y, color):
        if 0 <= x < self.display.width and 0 <= y < self.display.height:
            self.display.pixel(int(x), int(y), color)

    def line(self, x1, y1, x2, y2, color):
        self.display.line(x1, y1, x2, y2, color)

    def rect(self, x, y, width, height, color, fill=True):
        if fill:
            self.display.fill_rect(x, y, width, height, color)
        else:
            self.display.rect(x, y, width, height, color)

    def text(self, text, x, y, font=None, color=1, align="left"):
        if font is None:
            font = default_font
        self.bitmap_text(text, x, y, font, color, align)

    def present(self):
        self.display.show()
