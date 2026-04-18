import pygame
from config import display_wight, display_height

WINDOW_WIDTH = 1080
WINDOW_HEIGHT = 1080


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Angel dash")

    from levels.level_1 import run as level_1
    level_1(screen)

    pygame.quit()


if __name__ == "__main__":
    main()
