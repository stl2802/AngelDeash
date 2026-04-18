from pygame import *
from math import sqrt
import math
from config import *
from pyganim import PygAnimation


class Monster(sprite.Sprite):
    def __init__(self, hp, speed, attack, attack_range, x, y):
        sprite.Sprite.__init__(self)

        # Оригинальные параметры движения
        self.xvel = 0
        self.yvel = 0
        self.startX = x
        self.startY = y
        self.onGround = False
        self.hp = hp
        self.hp_max = hp
        self.speed = speed
        self.attack = attack
        self.state = "idle"
        self.player_x = 0
        self.player_y = 0
        self.vision_distance = 1000
        self.last_attack_time = 0
        self.attack_cooldown = 500 #milisec
        self.attack_range = attack_range

        self.low_hp_image = Surface((wight, height))
        self.low_hp_image.fill((255, 0, 0))
        # Для мерцания
        self.blink_timer = 0
        self.blink_interval = 10  # количество кадров между переключениями
        self.blink_state = True

        self.yvel = 0  # добавляем вертикальную скорость

        # Загрузка анимаций
        self.image = Surface((wight, height), SRCALPHA)  # Surface с прозрачностью
        self.rect = Rect(x, y, wight, height)

        # Проверка и загрузка анимации влево
        left_anim = []
        for frame_path in ANIMATION_MONSTER_runner[0]:
            try:
                frame = image.load(frame_path).convert_alpha()
                frame = transform.scale(frame, (wight, height))
                left_anim.append((frame, ANIMATION_DELAY_monster))
            except:
                print(f"Не удалось загрузить кадр: {frame_path}")
                # Создаем красный квадрат как заглушку
                frame = Surface((wight, height))
                frame.fill((255, 0, 0))
                left_anim.append((frame, ANIMATION_DELAY_monster))

        self.boltAnimLeft = PygAnimation(left_anim)
        self.boltAnimLeft.play()
        self.boltAnimLeft.blit(self.image, (0, 0))  # Отображаем первый кадр

    def update_player_position(self, x, y):
        self.player_x = x
        self.player_y = y

    def is_player_in_range(self, player):
        dx = player.rect.x - self.rect.x
        dy = player.rect.y - self.rect.y
        distance = sqrt(dx * dx + dy * dy)
        return distance <= self.attack_range
    def move_towards_player(self):
        dx = self.player_x - self.rect.x
        dy = self.player_y - self.rect.y
        distance = max(1, math.sqrt(dx * dx + dy * dy))
        if distance <= self.vision_distance:
            self.xvel = (dx / distance) * self.speed
            # вертикальная скорость управляется гравитацией, а не целенаправленно
            if abs(dx) > abs(dy):
                self.state = "right" if dx > 0 else "left"
            else:
                # Можно оставить как "down" или "up", но вертикальное движение не управляется напрямую
                self.state = "down" if dy > 0 else "up"
        else:
            self.xvel = 0
            self.state = "idle"

    def perform_attack(self,player):
        player.hit(self.attack)

    def try_attack(self, current_time, player):
        if self.is_player_in_range(player):
            if current_time - self.last_attack_time >= self.attack_cooldown:
                self.perform_attack(player)
                self.last_attack_time = current_time
    def update_animation(self):
        self.image.fill((0, 0, 0, 0))  # Очищаем с прозрачностью
        low_hp_threshold = 0.3 * self.hp_max
        if self.hp <= low_hp_threshold:
            self.image.fill((255, 0, 0))
        else:
            if self.state == "left":
                self.boltAnimLeft.blit(self.image, (0, 0))
            elif self.state == "right":
                self.boltAnimLeft.blit(self.image, (0, 0))
            elif self.state == "idle":
                self.boltAnimLeft.blit(self.image, (0, 0))

    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):
                if xvel > 0:
                    self.rect.right = p.rect.left
                if xvel < 0:
                    self.rect.left = p.rect.right
                if yvel > 0:
                    self.rect.bottom = p.rect.top
                    self.onGround = True
                    self.yvel = 0
                if yvel < 0:
                    self.rect.top = p.rect.bottom
                    self.yvel = 0

    def hit(self, damage):
        self.hp -= damage
        if self.hp <= 0:
            self.kill()



    def update(self, platforms):
        self.update_animation()

        self.move_towards_player()


        if not self.onGround:
            self.yvel += GRAVITY


        self.rect.y += self.yvel
        self.onGround = False
        self.collide(0, self.yvel, platforms)


        self.rect.x += self.xvel
        self.collide(self.xvel, 0, platforms)

class BOSS_first_level(Monster):
    pass