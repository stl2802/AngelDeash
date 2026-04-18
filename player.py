from pygame import *
from math import sqrt
from config import (MOVE_SPEED,wight,height,COLOR, JUMP_POWER, GRAVITY,ANIMATION_STAY,ANIMATION_DELAY,ANIMATION_RIGHT,ANIMATION_JUMP_RIGHT,ANIMATION_JUMP,
                    ANIMATION_LEFT,ANIMATION_JUMP_LEFT, ANIMATION_ATACK, ATACK,display_wight, display_height)
from platform import BlockDie,BlockTeleport, BlockStorege
from pyganim import PygAnimation

class Player(sprite.Sprite):
    def __init__(self,x,y):
        sprite.Sprite.__init__(self)
        self.xvel = 0
        self.startX = x
        self.startY = y
        self.image = Surface((wight,height))
        self.image.fill(Color(COLOR))
        self.rect = Rect(x, y, wight, height)
        self.yvel = 0
        self.onGround = False
        self.speed = MOVE_SPEED

        self.attack_cooldown = 500
        self.damage = ATACK
        self.last_attack_time = -500
        self.is_attacking = False
        self.attack_duration = 200  # мс — длительность лока атаки
        self.attack_start_time = 0

        self.hp = 10

        # дэш
        self.is_dashing = False
        self.dash_speed = 40
        self.dash_duration = 150       # мс — сколько длится дэш
        self.dash_cooldown = 1000      # мс — кулдаун между дэшами
        self.dash_start_time = 0
        self.last_dash_time = -1000
        self.dash_direction = 1        # 1 = вправо, -1 = влево
        self.facing = 1                # последнее направление взгляда
        self.dash_monsters = []        # мобы которым ещё не нанесён урон в этом дэше

        #######
        self.image.set_colorkey(Color(COLOR))  # делаем фон прозрачным

        self.boltAnimAttack = PygAnimation(ANIMATION_ATACK)
        self.boltAnimAttack.play()

        boltAnim = []
        for anim in ANIMATION_RIGHT:
            boltAnim.append((anim, ANIMATION_DELAY))
        self.boltAnimRight = PygAnimation(boltAnim)
        self.boltAnimRight.play()
        #        Анимация движения влево
        boltAnim = []
        for anim in ANIMATION_LEFT:
            boltAnim.append((anim, ANIMATION_DELAY))
        self.boltAnimLeft = PygAnimation(boltAnim)
        self.boltAnimLeft.play()

        self.boltAnimStay = PygAnimation(ANIMATION_STAY)
        self.boltAnimStay.play()
        self.boltAnimStay.blit(self.image, (0, 0))

        self.boltAnimJumpLeft = PygAnimation(ANIMATION_JUMP_LEFT)
        self.boltAnimJumpLeft.play()

        self.boltAnimJumpRight = PygAnimation(ANIMATION_JUMP_RIGHT)
        self.boltAnimJumpRight.play()

        self.boltAnimJump = PygAnimation(ANIMATION_JUMP)
        self.boltAnimJump.play()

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
                if isinstance(p, BlockDie):  # если пересакаемый блок - blocks.BlockDie
                    self.hit(10000)
                elif isinstance(p, BlockTeleport):
                    self.teleporting(p.goX, p.goY)
                elif isinstance(p, BlockStorege):
                    p.open(self)

    def die(self):
        time.wait(500)
        self.teleporting(self.startX, self.startY)
        self.hp = 10
        self.speed = MOVE_SPEED
        self.damage = ATACK

    def hit(self, demage):
        if self.is_dashing:
            return
        self.hp -= demage

    def teleporting(self, goX, goY):
        self.rect.x = goX
        self.rect.y = goY

    def runa_run(self):
        self.speed += 4
    def runa_defer(self):
        self.hp += 10
    def runa_atack(self):
        self.damage += self.damage

    def closely_monster_position(self, monster):
        dx = monster.rect.x - self.rect.x
        dy = monster.rect.y - self.rect.y
        distance = sqrt(dx * dx + dy * dy)
        return distance

    def attack(self, monster):
        monster.hit(self.damage)

    def try_attack(self, current_time, monster):
        if self.is_attacking:
            return
        if current_time - self.last_attack_time < self.attack_cooldown:
            return
        self.is_attacking = True
        self.attack_start_time = current_time
        self.last_attack_time = current_time
        self.boltAnimAttack._finished = False
        self.boltAnimAttack._current = 0
        self.boltAnimAttack._elapsed = 0
        self.boltAnimAttack.play(loop=False)
        if self.closely_monster_position(monster) < 100:
            self.attack(monster)

    def try_dash(self, current_time, monsters):
        if self.is_dashing:
            return
        if current_time - self.last_dash_time < self.dash_cooldown:
            return
        self.hp -= 1
        self.is_dashing = True
        self.dash_start_time = current_time
        self.last_dash_time = current_time
        self.dash_direction = self.facing
        self.dash_monsters = list(monsters)  # сохраняем список мобов для проверки во время дэша

    def update(self, left, right, up, platforms):
        if self.hp <= 0:
            self.die()

        current_time = time.get_ticks()

        # завершаем дэш
        if self.is_dashing:
            if current_time - self.dash_start_time >= self.dash_duration:
                self.is_dashing = False
                self.dash_monsters = []
            else:
                self.xvel = self.dash_direction * self.dash_speed
                self.image.fill(Color(COLOR))
                self.boltAnimAttack.blit(self.image, (0, 0))
                self.rect.x += self.xvel
                self.collide(self.xvel, 0, platforms)
                if not self.onGround:
                    self.yvel += GRAVITY
                self.onGround = False
                self.rect.y += self.yvel
                self.collide(0, self.yvel, platforms)
                # наносим урон мобам при касании во время дэша
                for monster in list(self.dash_monsters):
                    if self.rect.colliderect(monster.rect):
                        monster.hit(self.damage * 2)
                        self.dash_monsters.remove(monster)
                return

        if self.is_attacking:
            self.image.fill(Color(COLOR))
            self.boltAnimAttack.blit(self.image, (0, 0))
            if current_time - self.attack_start_time >= self.attack_duration:
                self.is_attacking = False
            if not self.onGround:
                self.yvel += GRAVITY
            self.onGround = False
            self.rect.y += self.yvel
            self.collide(0, self.yvel, platforms)
            return

        if left:
            self.facing = -1
        if right:
            self.facing = 1

        if up:
            if self.onGround:
                self.yvel = -JUMP_POWER
                self.image.fill(Color(COLOR))
                self.boltAnimJump.blit(self.image, (0, 0))
        if left:
            self.xvel = -self.speed
            self.image.fill(Color(COLOR))
            if up:  # для прыжка влево есть отдельная анимация
                self.boltAnimJumpLeft.blit(self.image, (0, 0))
            else:
                self.boltAnimLeft.blit(self.image, (0, 0))

        if right:
            self.xvel = self.speed
            self.image.fill(Color(COLOR))
            if up:
                self.boltAnimJumpRight.blit(self.image, (0, 0))
            else:
                self.boltAnimRight.blit(self.image, (0, 0))

        if right and left:
            self.xvel = 0

        if not (left or right):  # стоим, когда нет указаний идти
            self.xvel = 0
            if not up:
                self.image.fill(Color(COLOR))
                self.boltAnimStay.blit(self.image, (0, 0))

        if not self.onGround:
            self.yvel += GRAVITY

        self.onGround = False
        self.rect.y += self.yvel
        self.collide(0, self.yvel, platforms)

        self.rect.x += self.xvel  # переносим свои положение на xvel
        self.collide(self.xvel, 0, platforms)

class UI:
    def __init__(self, screen, font, hero):
        self.screen = screen
        self.font = font
        self.hero = hero

        self.warning_image = image.load("tilesets/hero/UI/hp_alarm.png").convert_alpha()

    def draw(self):
        if self.hero.hp < 3:
            self.screen.blit(self.warning_image, (0, 0))
        else:
            pass

        info = [
            f"Hp: ({self.hero.hp})",
      #      f"Speed({self.hero.speed})"
        ]
        for i, text in enumerate(info):
            debug_surf = self.font.render(text, True, (255, 255, 255))
            self.screen.blit(debug_surf, (display_wight//2, display_height-50))
