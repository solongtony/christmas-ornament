
# SSD1306 Project

A basic MicroPython app to use the SSD1306 display from an RP2350-Zero.


### SSD1306 Driver

Based on the SSD1306 MicroPython driver from
[micropython-lib](https://github.com/micropython/micropython-lib).

Original source:
https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/display/ssd1306/ssd1306.py

Local modifications:
- Changed I2C framebuffer transfers to use 16-byte chunks
  to avoid I2C transfer timeouts on the RP2350.
