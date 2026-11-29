from lib.ssd1306_mod import SSD1306_I2C
from src.config import (
    DISPLAY_WIDTH,
    DISPLAY_HEIGHT,
    DISPLAY_ADDRESS,
    I2C_CHUNK_SIZE,
    create_i2c
)
from src.scroll_text import ScrollText
from src.wrapped_scroll_text import WrappedScrollText

class Display:

    def __init__(self):
        self.i2c = create_i2c()

        devices = self.i2c.scan()

        if DISPLAY_ADDRESS not in devices:
            raise RuntimeError(
                "SSD1306 not found. I2C devices: "
                + str([hex(d) for d in devices])
            )

        self.oled = SSD1306_I2C(
            DISPLAY_WIDTH,
            DISPLAY_HEIGHT,
            self.i2c,
            addr=DISPLAY_ADDRESS,
            chunk_size=I2C_CHUNK_SIZE
        )

        self.scroll_objects = []


    @property
    def width(self):
        return self.oled.width


    @property
    def height(self):
        return self.oled.height


    def add(self, scroll):
        """Returns the display for fluent chaining."""
        print(scroll)
        if not scroll.finished:
            self.scroll_objects.append(scroll)
        return self


    def update(self):
        self.oled.fill(0)

        current = self.scroll_objects
        self.scroll_objects = []

        for obj in current:
            obj.update(self.width, self.height)

            if not obj.finished:
                obj.draw(self.oled)
                self.scroll_objects.append(obj)

        self.oled.show()