from ui.screen import Screen


class OrnamentScreen(Screen):
    def render(self, canvas):
        canvas.fill(0)
        canvas.rect(10, 10, 300, 460, 1, fill=False)
        canvas.text("Merry Christmas", 20, 30)
        canvas.text("2026", 130, 80)
        canvas.present()


class Ornament:
    def __init__(self, canvas):
        self.canvas = canvas
        self.screen = OrnamentScreen()

    def run(self):
        self.screen.render(self.canvas)
