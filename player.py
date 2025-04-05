from pygame import *
import pyganim
from platform import BlockDie,BlockTeleport
from config import wight,height,COLOR,ANIMATION_RIGHT,ANIMATION_DELAY,ANIMATION_JUMP,ANIMATION_LEFT,ANIMATION_JUMP_LEFT,ANIMATION_STAY,ANIMATION_JUMP_RIGHT,JUMP_POWER,GRAVITY,MOVE_SPEED
class Player(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.xvel = 0
        self.startX = x
        self.startY = y
        self.image = Surface((wight, height))
        self.image.fill(Color(COLOR))
        self.rect = Rect(x, y, wight, height)
        self.yvel = 0
        self.onGround = False  # Изначально персонаж не на земле

        # Анимации
        self.image.set_colorkey(Color(COLOR))

        # Инициализация всех анимаций
        self.init_animations()

        # Принудительная проверка коллизии при спавне
        self.rect.bottom = y  # Устанавливаем нижнюю границу персонажа на y
        self.check_initial_collision = True

    def init_animations(self):
        """Инициализация всех анимаций персонажа"""
        self.boltAnimRight = pyganim.PygAnimation(
            [(anim, ANIMATION_DELAY) for anim in ANIMATION_RIGHT])
        self.boltAnimLeft = pyganim.PygAnimation(
            [(anim, ANIMATION_DELAY) for anim in ANIMATION_LEFT])
        self.boltAnimStay = pyganim.PygAnimation(ANIMATION_STAY)
        self.boltAnimJumpLeft = pyganim.PygAnimation(ANIMATION_JUMP_LEFT)
        self.boltAnimJumpRight = pyganim.PygAnimation(ANIMATION_JUMP_RIGHT)
        self.boltAnimJump = pyganim.PygAnimation(ANIMATION_JUMP)

        # Запуск всех анимаций
        self.boltAnimRight.play()
        self.boltAnimLeft.play()
        self.boltAnimStay.play()
        self.boltAnimJumpLeft.play()
        self.boltAnimJumpRight.play()
        self.boltAnimJump.play()

    def update(self, left, right, up, platforms):
        # Обработка управления
        if up and self.onGround:
            self.yvel = -JUMP_POWER
            self.onGround = False
            self.image.fill(Color(COLOR))
            self.boltAnimJump.blit(self.image, (0, 0))

        if left:
            self.xvel = -MOVE_SPEED
            self.image.fill(Color(COLOR))
            if not self.onGround:
                self.boltAnimJumpLeft.blit(self.image, (0, 0))
            else:
                self.boltAnimLeft.blit(self.image, (0, 0))

        if right:
            self.xvel = MOVE_SPEED
            self.image.fill(Color(COLOR))
            if not self.onGround:
                self.boltAnimJumpRight.blit(self.image, (0, 0))
            else:
                self.boltAnimRight.blit(self.image, (0, 0))

        if not (left or right):
            self.xvel = 0
            if self.onGround:
                self.image.fill(Color(COLOR))
                self.boltAnimStay.blit(self.image, (0, 0))

        # Применение гравитации
        if not self.onGround:
            self.yvel += GRAVITY

        # Первоначальная проверка коллизии (только при первом обновлении)
        if self.check_initial_collision:
            self.rect.y += 1  # Небольшое смещение вниз
            self.collide(0, 1, platforms)  # Проверка коллизии с платформами
            self.check_initial_collision = False

        # Движение по вертикали
        self.rect.y += self.yvel
        self.onGround = False  # Сбрасываем перед проверкой коллизии
        self.collide(0, self.yvel, platforms)

        # Движение по горизонтали
        self.rect.x += self.xvel
        self.collide(self.xvel, 0, platforms)

    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):
                if xvel > 0:
                    self.rect.right = p.rect.left
                elif xvel < 0:
                    self.rect.left = p.rect.right

                if yvel > 0:
                    self.rect.bottom = p.rect.top
                    self.onGround = True
                    self.yvel = 0
                elif yvel < 0:
                    self.rect.top = p.rect.bottom
                    self.yvel = 0

                if isinstance(p, BlockDie):
                    self.die()
                elif isinstance(p, BlockTeleport):
                    self.teleporting(p.goX, p.goY)