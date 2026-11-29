class ScrollText:

    def __init__(
        self,
        text,
        x,
        y,
        speed=1,
        on_last_char_enter=None,
        on_last_char_exit=None
    ):
        self.text = text
        self.x = x
        self.y = y
        self.speed = speed
        self.width = len(text) * 8

        self.on_last_char_enter = on_last_char_enter
        self.on_last_char_exit = on_last_char_exit

        self.last_char_entered = False
        self.last_char_exited = False
        self.finished = False

    def update(self, display_width):
        old_x = self.x
        self.x -= self.speed

        if (
            not self.last_char_entered
            and old_x + self.width - 8 >= display_width
            and self.x + self.width - 8 < display_width
        ):
            self.last_char_entered = True

            if self.on_last_char_enter:
                self.on_last_char_enter(self)

        if (
            old_x + self.width > 0
            and self.x + self.width <= 0
        ):
            self.last_char_exited = True
            self.finished = True

            if self.on_last_char_exit:
                self.on_last_char_exit(self)

