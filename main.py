import random
import time

from src.display import Display
from src.scroll_text import ScrollText
from src.wrapped_scroll_text import WrappedScrollText

display = Display()
delay_ms = 20

def randRow():
    return random.randint(0, display.height // 8 - 1) * 8


# Continuous style, new scrolling text shows up immediately after the end of the current text.
# def repeat_on_enter(scroll):
#     display.add_scroll_text(
#         scroll.text,
#         x=scroll.x + scroll.width,
#         y = random.randint(0, display.height // 8 - 1) * 8,
#         on_last_char_enter=repeat_on_enter   # Continuous Loop
#     )


# The new copy of the scrolling text appears only after the old text scrolls off the line.
def repeat_on_exit(scroll):
    global delay_ms
    delay_ms = 1
    display.add(
        ScrollText(
            scroll.text,
            x=display.width,                        # Start at right edge of screen.
            y=randRow(),                            # Pick a random row.
            on_last_char_exit=repeat_on_line_exit   # Delayed, then scroll the other way!
    ))


# Continuously repeat vertically scrolling, wrapped lines of text.
# def repeat_on_line_enter(scroll):
#     display.add(
#         WrappedScrollText(
#             scroll.text,
#             width=display.width,
#             y=scroll.y + scroll.height,
#             on_last_line_enter=repeat_on_enter   # Continuous Loop
#     ))

def repeat_on_line_exit(scroll):
    global delay_ms
    delay_ms = 20
    display.add(
        WrappedScrollText(
            scroll.text,
            width=display.width,
            y=display.height,                   # Start at the bottom of the screen.
            on_last_line_exit=repeat_on_exit    # Delayed, then scroll the other way!
    ))

# display.add(
#     ScrollText(
#         "Merry Christmas Animal, Grover, Bert, Ernie, Kermit, and Big Bird!",
#         y=display.height // 2,
#         #on_last_char_enter=repeat_on_enter  # Continuous
#         on_last_char_exit=repeat_on_exit   # Delayed
# ))

display.add(
    WrappedScrollText(
        "Merry Christmas Animal, Grover, Bert, Ernie, Kermit, and Big Bird!",
        width=display.width,
        y=display.height,
        on_last_line_exit=repeat_on_exit
))

while True:
    display.update()
    print(f"delay_ms: {delay_ms}")
    time.sleep_ms(delay_ms)
