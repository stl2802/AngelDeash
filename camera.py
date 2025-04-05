import pygame
from config import display_wight,display_height

class Camera:
    def __init__(self, camera_func, width, height):
        self.camera_func = camera_func
        self.state = pygame.Rect(0, 0, width, height)

    def apply(self, target):
        return target.rect.move(-self.state.x, -self.state.y)

    def update(self, target):
        self.state = self.camera_func(self.state, target.rect)


def camera_configure(camera, target_rect):
    l = -target_rect.x + display_wight // 2
    t = -target_rect.y + display_height // 2

    # Жёсткая привязка к герою (без ограничения границ для теста)
    return pygame.Rect(l, t, camera.width, camera.height)