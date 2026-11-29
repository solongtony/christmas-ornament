
# This list has to be kept in sync with the project.
mpremote connect /dev/ttyACM0 fs cp main.py :main.py
mpremote connect /dev/ttyACM0 fs cp lib/ssd1306_mod.py :lib/ssd1306_mod.py
mpremote connect /dev/ttyACM0 fs cp src/__init__.py :src/__init__.py
mpremote connect /dev/ttyACM0 fs cp src/config.py :src/config.py
mpremote connect /dev/ttyACM0 fs cp src/display.py :src/display.py
mpremote connect /dev/ttyACM0 fs cp src/scroll_text.py :src/scroll_text.py
mpremote connect /dev/ttyACM0 fs cp src/wrapped_scroll_text.py :src/wrapped_scroll_text.py

# Reset the device after uploading
mpremote connect /dev/ttyACM0 reset
