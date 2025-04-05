import pygame
import pytmx
from pygame import *
from config import *
from player import Player
from platform import Platform, BlockDie
from camera import Camera, camera_configure


def load_level(filename):
    tmx_data = pytmx.load_pygame(filename)
    return tmx_data


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((display_wight, display_height))
    pygame.display.set_caption("Angel dash")

    try:
        bg = pygame.image.load("img/bg.jpg").convert()
    except:
        bg = Surface((display_wight, display_height))
        bg.fill(Color("#000000"))

    try:
        pygame.mixer.music.load("tilesets/measik/Neon_Genesis_Evangelion_-_Opening_63868527.ogg")
        pygame.mixer.music.play(-1)
    except:
        print("Не удалось загрузить музыку")

    left = right = False
    up = False

    tmx_data = load_level("levels/1.tmx")
    if not tmx_data:
        print("Не удалось загрузить уровень")
        return

    # Размеры уровня в пикселях
    level_width = tmx_data.width * tmx_data.tilewidth
    level_height = tmx_data.height * tmx_data.tileheight

    camera = Camera(camera_configure, level_width, level_height)
    timer = pygame.time.Clock()

    entities = pygame.sprite.Group()
    platforms = []
    animatedEntities = pygame.sprite.Group()

    # Загрузка слоев
    startX, startY = startkordx, startkordy
    found_start = False

    for layer in tmx_data.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, gid in layer:
                if gid == 0:  # Пустая клетка
                    continue

                tile_x = x * tmx_data.tilewidth
                tile_y = y * tmx_data.tileheight

                # Платформы (слой 1)
                if layer.name == "Слой тайлов 1":
                    if gid == 11:  # GID платформы
                        pf = Platform(tile_x, tile_y)
                        entities.add(pf)
                        platforms.append(pf)

                # Стартовая позиция (слой 2)
                elif layer.name == "Слой тайлов 2":
                    if gid == 31:  # GID стартовой позиции
                        startX, startY = tile_x, tile_y
                        found_start = True


    hero = Player(startX, startY)
    entities.add(hero)


    running = True
    while running:
        for e in pygame.event.get():
            if e.type == QUIT:
                running = False
            elif e.type == KEYDOWN:
                if e.key == K_LEFT:
                    left = True
                elif e.key == K_RIGHT:
                    right = True
                elif e.key == K_UP:
                    up = True
                elif e.key == K_ESCAPE:
                    running = False
            elif e.type == KEYUP:
                if e.key == K_LEFT:
                    left = False
                elif e.key == K_RIGHT:
                    right = False
                elif e.key == K_UP:
                    up = False

        hero.update(left, right, up, platforms)
        camera.update(hero)

        screen.blit(bg, (0, 0))




        # Рисуем все объекты с учетом камеры
        for e in entities:
            screen.blit(e.image, camera.apply(e))

        pygame.display.flip()
        timer.tick(60)


if __name__ == "__main__":
    main()