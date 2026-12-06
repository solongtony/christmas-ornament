import time

from machine import I2C, Pin

from app.ornament import Ornament
from drivers.ssd1306_mod import SSD1306_I2C
from graphics.ssd1306_canvas import SSD1306Canvas


def main():
    """The main entry point for the RP2350 with SSD1306 disaply."""
    i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400_000)

    display = SSD1306_I2C(128, 64, i2c, chunk_size=128)
    canvas = SSD1306Canvas(display)

    ornament = Ornament(canvas)

    frame_interval_ms = 10
    last_update = time.ticks_ms()

    while True:
        now = time.ticks_ms()
        elapsed_ms = time.ticks_diff(now, last_update)
        last_update = now

        if ornament.update(elapsed_ms):
            ornament.render()

        time.sleep_ms(frame_interval_ms)

        # DEBUG: render every time but log only if there was an update
        # changed = ornament.update(elapsed_ms)
        # if changed:
        #     print("elapsed:", elapsed_ms, "changed:", changed)

        # ornament.render()
        # time.sleep_ms(30)

    # DEBUG: just always render
    # while True:
    #     ornament.render()
    #     time.sleep_ms(1000)


main()
