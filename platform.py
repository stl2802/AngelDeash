from pygame import *
from config import PLATFORM_WIDTH, PLATFORM_HEIGHT, PLATFORM_COLOR,ANIMATION_PLATFORM_DEFOULTCHEST,TEXTURE_CHEST_CLOSE,TEXTURE_CHEST_OPEN
from pyganim import PygAnimation
class Platform(sprite.Sprite):
    def __init__(self,x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT))
        self.image = image.load("tilesets/map/1/CastleTiles.png")
        self.rect = Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT)
class BlockDie(Platform):
    def __init__(self, x, y):
        Platform.__init__(self, x, y)
        self.image = image.load("tilesets/map/1/InfernoTiles.png").convert_alpha()

ANIMATION_BLOCKTELEPORT = [
            ("tilesets/map/2D Isometric Portal/1/Dimensional_Portal_1.png"),
            ('tilesets/map/2D Isometric Portal/1/Dimensional_Portal_2.png'),
            ('tilesets/map/2D Isometric Portal/1/Dimensional_Portal_3.png'),
            ('tilesets/map/2D Isometric Portal/1/Dimensional_Portal_4.png'),
            ('tilesets/map/2D Isometric Portal/1/Dimensional_Portal_5.png'),
            ('tilesets/map/2D Isometric Portal/1/Dimensional_Portal_6.png'),
                          ]

class BlockTeleport(sprite.Sprite):
    def __init__(self, x, y, goX, goY):
        sprite.Sprite.__init__(self)
        self.goX = goX
        self.goY = goY

        self.valid_frames = []
        for frame in ANIMATION_BLOCKTELEPORT:
            self.valid_frames.append((frame, 120))
        self.animation = PygAnimation(self.valid_frames)
        self.animation.play()  # Запускаем анимацию один раз
        self.image = Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT), SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.animation.blit(self.image, (0, 0))
        # Для отладки
        print(f"Телепорт создан на ({x}, {y}) с {len(self.valid_frames)} кадрами анимации")

    def update(self):
        self.image.fill((0, 0, 0, 0))
        self.animation.blit(self.image, (0, 0))

class BlockExit(sprite.Sprite):
    """Портал выхода с уровня. При касании игрока вызывает engine.transition()."""
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        frames = [(f, 120) for f in ANIMATION_BLOCKTELEPORT]
        self.animation = PygAnimation(frames)
        self.animation.play()
        self.image = Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT), SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.animation.blit(self.image, (0, 0))
        self.triggered = False

    def update(self):
        self.image.fill((0, 0, 0, 0))
        self.animation.blit(self.image, (0, 0))


class BlockStorege(sprite.Sprite):
    def __init__(self,x, y, type):
        sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.rect = Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT)
        self.type = type

        self.is_opened = False
        self.is_animating = False
        self.animation_frame = 0
        self.animation_speed = 0.2  # Скорость анимации (меньше = медленнее)
        self.animation_timer = 0

        self.closed_texture = image.load(TEXTURE_CHEST_CLOSE).convert_alpha()
        self.opened_texture = image.load(TEXTURE_CHEST_OPEN).convert_alpha()

        self.open_animation_frames = []
        for frame_path in ANIMATION_PLATFORM_DEFOULTCHEST:
            frame = image.load(frame_path).convert_alpha()
            self.open_animation_frames.append(frame)

        self.image = self.closed_texture
        self.rect = self.image.get_rect(topleft=(x, y))

    def open(self,player):
        if not self.is_opened and not self.is_animating:
            self.is_animating = True
            self.animation_timer = 0

        if self.is_opened == False:
            if self.type == 'defer':
                player.runa_defer()
                self.onopened = True
            elif self.type == 'run':
                self.onopened = True
                self.image.fill((0, 0, 0, 0))
                player.runa_run()
            elif self.type == 'atack':
                self.onopened = True
                player.runa_atack()
            self.rect = Rect(self.x,self.y,0,0)

    def update(self):
        if self.is_animating:
            self.animation_timer += self.animation_speed

            if self.animation_timer < len(self.open_animation_frames):
                frame_index = int(self.animation_timer)
                self.image = self.open_animation_frames[frame_index]
            else:
                self.is_animating = False
                self.is_opened = True
                self.image = self.opened_texture