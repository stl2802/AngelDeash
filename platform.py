from pygame import *
import pyganim
from config import PLATFORM_WIDTH, PLATFORM_HEIGHT, PLATFORM_COLOR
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

class BlockTeleport(Platform):
    def __init__(self, x, y, goX, goY):
        Platform.__init__(self, x, y)
        self.goX = goX  # координаты назначения перемещения
        self.goY = goY  # координаты назначения перемещения
        boltAnim = []
        for anim in ANIMATION_BLOCKTELEPORT:
            boltAnim.append((anim, 150))
        self.boltAnim = pyganim.PygAnimation(boltAnim)
        self.boltAnim.play()
        self.image = Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT)).convert_alpha() # Важное изменение
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.image.fill((0,0,0,0)) # заполняем полностью прозрачным цветом
        self.boltAnim.blit(self.image, (0, 0))
