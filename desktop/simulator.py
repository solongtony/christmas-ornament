import argparse

import pygame

from app.ornament import Ornament
from desktop.canvas import DesktopCanvas


def parse_args():
    parser = argparse.ArgumentParser(description="Run the Christmas ornament simulator")
    parser.add_argument(
        "--scale",
        type=int,
        default=1,
        help="integer display scale factor (default: 1)",
    )
    args = parser.parse_args()
    if args.scale < 1:
        parser.error("--scale must be at least 1")
    return args


def main():
    args = parse_args()
    pygame.init()

    logical_size = (128, 64)
    display_surface = pygame.display.set_mode(
        (logical_size[0] * args.scale, logical_size[1] * args.scale)
    )
    surface = (
        display_surface
        if args.scale == 1
        else pygame.Surface(logical_size)
    )
    pygame.display.set_caption("Christmas Ornament")

    canvas = DesktopCanvas(surface, display_surface)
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
