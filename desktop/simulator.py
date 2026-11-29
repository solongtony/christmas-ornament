import pygame

from app.ornament import Ornament
from desktop.canvas import DesktopCanvas


def main():
    pygame.init()

    surface = pygame.display.set_mode((320, 480))
    pygame.display.set_caption("Christmas Ornament")

    canvas = DesktopCanvas(surface)
    ornament = Ornament(canvas)

    ornament.run()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


if __name__ == "__main__":
    main()
