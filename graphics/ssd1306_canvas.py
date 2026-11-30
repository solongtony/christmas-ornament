from graphics.canvas import Canvas


class SSD1306Canvas(Canvas):
    def __init__(self, display):
        self.display = display

    def fill(self, color):
        self.display.fill(color)

    def pixel(self, x, y, color):
        self.display.pixel(x, y, color)

    def line(self, x1, y1, x2, y2, color):
        self.display.line(x1, y1, x2, y2, color)

    def rect(self, x, y, width, height, color, fill=True):
        if fill:
            self.display.fill_rect(x, y, width, height, color)
        else:
            self.display.rect(x, y, width, height, color)

    def text(self, text, x, y, font=None, color=1):
        self.display.text(text, x, y, color)

    def present(self):
        self.display.show()
