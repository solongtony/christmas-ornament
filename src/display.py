from lib.ssd1306_mod import SSD1306_I2C
from src.config import (
    DISPLAY_WIDTH,
    DISPLAY_HEIGHT,
    DISPLAY_ADDRESS,
    I2C_CHUNK_SIZE,
    create_i2c
)
from src.scroll_text import ScrollText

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

        self.scroll_texts = []

    @property
    def width(self):
        return self.oled.width

    @property
    def height(self):
        return self.oled.height

    def add_scroll_text(
        self,
        text,
        y=28,
        x=None,
        speed=1,
        on_last_char_enter=None,
        on_last_char_exit=None
    ):
        if x is None:
            x = self.width

        scroll = ScrollText(
            text,
            x,
            y,
            speed,
            on_last_char_enter,
            on_last_char_exit
        )

        self.scroll_texts.append(scroll)
        return scroll

    def update(self):
        self.oled.fill(0)

        # Process the objects that existed at the start of this update.
        # Objects created by callbacks will be processed next update.
        current = self.scroll_texts
        self.scroll_texts = []

        for scroll in current:
            scroll.update(self.width)

            if not scroll.finished:
                self.oled.text(
                    scroll.text,
                    scroll.x,
                    scroll.y
                )
                self.scroll_texts.append(scroll)

        self.oled.show()