import random
import time

from src.display import Display

display = Display()


# Continuous style, new scrolling text shows up immediately after the end of the current text.
def repeat_on_enter(scroll):
    display.add_scroll_text(
        scroll.text,
        x=scroll.x + scroll.width,
        y = random.randint(0, display.height // 8 - 1) * 8,
        on_last_char_enter=repeat_on_enter
    )


# The new copy of the scrolling text appears only after the old text scrolls off the line.
def repeat_on_exit(scroll):
    display.add_scroll_text(
        scroll.text,
        y = random.randint(0, display.height // 8 - 1) * 8,
        on_last_char_exit=repeat_on_exit
    )


# display.add_scroll_text(
#     "Merry Christmas Animal, Grover, Bert, Ernie, Kermit, and Big Bird!",
#     y=28,
#     #on_last_char_enter=repeat_on_enter  # Continuous
#     on_last_char_exit=repeat_on_exit   # Delayed
# )

display.add_wrapped_scroll_text(
    "Merry Christmas Animal, Grover, Bert, Ernie, Kermit, and Big Bird!",
    y=48
)

while True:
    display.update()
    time.sleep_ms(10)
