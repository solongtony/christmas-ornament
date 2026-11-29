
# SSD1306 Project

A basic MicroPython app to use the SSD1306 display from an RP2350-Zero.

## Dependencies

mpremote - a MicroPython tool.

### MicroPython Firmware

See https://docs.waveshare.com/Raspberry-Pi-Pico-MicroPython-Tutorial/

The board uses the Waveshare RP2350A MicroPython firmware:
https://files.waveshare.com/wiki/RP2350-Plus/WAVESHARE-RP2350A-Board.zip

- Firmware: `WAVESHARE-RP2350A-20260609-v1.29.0-4MB.uf2`
- MicroPython: `v1.29.0-preview.349.gaf38ee165f.dirty`
- Target: Waveshare RP2350A Board
- Flash configuration: 4 MB

The firmware UF2 is available from Waveshare's RP2350A firmware package.

To install:

1. Disconnect the board.
2. Hold the BOOT button while connecting USB.
3. Wait for the RP2350 mass-storage drive to appear.
4. Copy the UF2 firmware file to that drive.
5. Wait for the board to reboot.

The firmware provides a USB serial REPL accessible through `mpremote`:

```bash
mpremote connect /dev/ttyACM0 repl
```

## SSD1306 Driver

Based on the SSD1306 MicroPython driver from
[micropython-lib](https://github.com/micropython/micropython-lib).

Original source:
https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/display/ssd1306/ssd1306.py

Local modifications:
- Changed I2C framebuffer transfers to use 16-byte chunks
  to avoid I2C transfer timeouts on the RP2350.
