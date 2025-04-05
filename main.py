import pygame
import os
from pygame import *
from config import display_wight, display_height, PLATFORM_WIDTH, PLATFORM_HEIGHT, PLATFORM_COLOR, startkordx, \
    startkordy
from player import Player
from platform import Platform, BlockDie, BlockTeleport
from camera import Camera, camera_configure

# Уровень в виде списка строк (ширина 20, высота 15)
# ' ' - пустота, 'P' - платформа, 'S' - старт, 'D' - смертельный блок
LEVEL = [
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "                    ",
    "          s         ",
    "    P           P   ",
    "PPPPPPPPPPPPPPPPPPPP",
    "                    ",
    "                   "
]


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((display_wight, display_height))
    pygame.display.set_caption("Angel dash")

    # Загрузка фона (если нет - чёрный)
    try:
        bg = pygame.image.load("img/bg.jpg").convert()
    except:
        bg = Surface((display_wight, display_height))
        bg.fill(Color("#000000"))

    # Загрузка музыки (если нет - пропускаем)
    try:
        pygame.mixer.music.load("tilesets/measik/Neon_Genesis_Evangelion_-_Opening_63868527.ogg")
        pygame.mixer.music.play(-1)
    except:
        print("Не удалось загрузить музыку")

    left = right = False
    up = False

    # Создаём группы спрайтов
    entities = pygame.sprite.Group()
    platforms = []
    animatedEntities = pygame.sprite.Group()

    # Размеры уровня в пикселях
    level_width = len(LEVEL[0]) * PLATFORM_WIDTH
    level_height = len(LEVEL) * PLATFORM_HEIGHT

    # Инициализация камеры
    camera = Camera(camera_configure, level_width, level_height)
    timer = pygame.time.Clock()

    # Загрузка уровня из списка LEVEL
    startX, startY = startkordx, startkordy  # значения по умолчанию

    for y in range(len(LEVEL)):
        for x in range(len(LEVEL[y])):
            char = LEVEL[y][x]
            pos_x = x * PLATFORM_WIDTH
            pos_y = y * PLATFORM_HEIGHT

            if char == 'P':  # Платформа
                pf = Platform(pos_x, pos_y)
                entities.add(pf)
                platforms.append(pf)

            elif char == 'S':  # Стартовая позиция
                startX, startY = pos_x, pos_y

            elif char == 'D':  # Смертельный блок
                bd = BlockDie(pos_x, pos_y)
                entities.add(bd)
                platforms.append(bd)

    # Создаём героя
    hero = Player(startX, startY)
    entities.add(hero)

    # Добавляем платформу под героя, если он в воздухе
    on_platform = False
    for platform in platforms:
        if (platform.rect.left <= hero.rect.centerx <= platform.rect.right and
                abs(hero.rect.bottom - platform.rect.top) < 5):
            on_platform = True
            break

    if not on_platform:
        spawn_platform = Platform(startX, startY + hero.rect.height)
        platforms.append(spawn_platform)
        entities.add(spawn_platform)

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

        # Обновление
        hero.update(left, right, up, platforms)
        camera.update(hero)
        animatedEntities.update()

        # Отрисовка
        screen.blit(bg, (0, 0))

        # Рисуем все объекты с учётом камеры
        for e in entities:
            screen.blit(e.image, camera.apply(e))

        # Отладочная информация
        debug_info = [
            f"Hero: ({hero.rect.x}, {hero.rect.y})",
            f"Camera: ({camera.state.x}, {camera.state.y})",
            f"Platforms: {len(platforms)}"
        ]

        for i, text in enumerate(debug_info):
            debug_surf = pygame.font.SysFont('Arial', 16).render(text, True, (255, 255, 255))
            screen.blit(debug_surf, (10, 10 + i * 20))

        pygame.display.flip()
        timer.tick(60)


if __name__ == "__main__":
    main()