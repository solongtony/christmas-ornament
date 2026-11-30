import pygame

from app.ornament import Ornament
from desktop.canvas import DesktopCanvas


def main():
    pygame.init()

    surface = pygame.display.set_mode((128, 64))
    pygame.display.set_caption("Christmas Ornament")

    canvas = DesktopCanvas(surface)
    ornament = Ornament(canvas)

    clock = pygame.time.Clock()
    running = True

    while running:
        elapsed_ms = clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        ornament.update(elapsed_ms)
        ornament.render()


if __name__ == "__main__":
    main()
