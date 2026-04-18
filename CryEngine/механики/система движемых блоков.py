import pygame
from random import randrange
from pygame import *

sk_w_h = 700
COLOR = "#3914af"

class BlockVoter(sprite.Sprite):
    def __init__(self, startX, startY):
        super().__init__()
        self.image = Surface((sk_w_h // 10, sk_w_h // 10))
        self.image.fill(Color(COLOR))
        self.rect = self.image.get_rect()
        self.rect.center = (startX, startY)
        self.xvel = 0
        self.yvel = 0
        self.onGround = False

    def update(self):
        if not self.onGround:
            self.yvel += 0.01  # Применяем гравитацию
        else:
            self.yvel = 0

        self.rect.y += self.yvel

        # Проверка на выход за нижнюю границу экрана
        if self.rect.bottom >= sk_w_h:
            self.rect.bottom = sk_w_h
            self.onGround = True

        self.collision()

    def collision(self):
        for block in entiti:
            if block != self and self.rect.colliderect(block.rect):
                if self.yvel > 0:  # Падаем на платформу
                    self.rect.bottom = block.rect.top
                    self.onGround = True
                    self.yvel = 0
                elif self.yvel < 0:  # Столкновение с платформой сверху
                    self.rect.top = block.rect.bottom
                    self.yvel = 0

def generate_unique_position(existing_positions, width, height):
    while True:
        startX = randrange(sk_w_h // 10, sk_w_h - sk_w_h // 10)
        startY = randrange(sk_w_h // 10, sk_w_h - sk_w_h // 10)
        new_rect = Rect(startX - width // 2, startY - height // 2, width, height)
        if not any(new_rect.colliderect(existing_rect) for existing_rect in existing_positions):
            return startX, startY

pygame.init()
screen = pygame.display.set_mode((sk_w_h, sk_w_h))
pygame.display.set_caption("вода")
background_colour = (234, 212, 252)
screen.fill(background_colour)

entiti = sprite.Group()
existing_positions = []

for i in range(10):
    startX, startY = generate_unique_position(existing_positions, sk_w_h // 10, sk_w_h // 10)
    block = BlockVoter(startX, startY)
    entiti.add(block)
    existing_positions.append(block.rect)

running = True

while running:
    for e in pygame.event.get():
        if e.type == QUIT:
            running = False

    entiti.update()  # Обновление всех спрайтов в группе
    screen.fill(background_colour)
    entiti.draw(screen)
    pygame.display.flip()

pygame.quit()