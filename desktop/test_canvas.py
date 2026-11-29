import pygame

from desktop.canvas import DesktopCanvas
from ui.screen import Screen


class TestScreen(Screen):

    def render(self, canvas):
        canvas.fill(0)
        canvas.rect(10, 10, 300, 460, 1, fill=False)
        canvas.text("Merry Christmas", 20, 30)
        canvas.text("2026", 130, 80)
        canvas.present()


pygame.init()

surface = pygame.display.set_mode((320, 480))
pygame.display.set_caption("Christmas Ornament")

canvas = DesktopCanvas(surface)
screen = TestScreen()

screen.render(canvas)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()