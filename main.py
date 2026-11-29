from drivers.ssd1306_canvas import SSD1306Canvas

from app.ornament import Ornament
from drivers.ssd1306_mod import SSD1306


def main():
    display = SSD1306(...)
    canvas = SSD1306Canvas(display)

    ornament = Ornament(canvas)
    ornament.run()


main()
