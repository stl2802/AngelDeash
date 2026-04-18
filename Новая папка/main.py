import pygame
import os
from pygame import *
from config import display_wight, display_height, PLATFORM_WIDTH, PLATFORM_HEIGHT, PLATFORM_COLOR,startkordx,startkordy
from player import Player
from platform import Platform,BlockDie,BlockTeleport
from camera import Camera, camera_configure




level = []
entities = pygame.sprite.Group()
animatedEntities = pygame.sprite.Group()
platforms = []


def loadLevel():
    global playerX, playerY  # объявляем глобальные переменные, это координаты героя

    levelFile = open('levels/1.txt')
    line = " "
    commands = []
    while line[0] != "/":  # пока не нашли символ завершения файла
        line = levelFile.readline()  # считываем построчно
        if line[0] == "[":  # если нашли символ начала уровня
            while line[0] != "]":  # то, пока не нашли символ конца уровня
                line = levelFile.readline()  # считываем построчно уровень
                if line[0] != "]":  # и если нет символа конца уровня
                    endLine = line.find("|")  # то ищем символ конца строки
                    level.append(line[0: endLine])  # и добавляем в уровень строку от начала до символа "|"

        if line[0] != "":  # если строка не пустая
            commands = line.split()  # разбиваем ее на отдельные команды
            if len(commands) > 1:  # если количество команд > 1, то ищем эти команды
                if commands[0] == "player":  # если первая команда - player
                    playerX = int(commands[1])  # то записываем координаты героя
                    playerY = int(commands[2])
                if commands[0] == "portal":  # если первая команда portal, то создаем портал
                    tp = BlockTeleport(int(commands[1]), int(commands[2]), int(commands[3]), int(commands[4]))
                    entities.add(tp)
                    platforms.append(tp)
                    animatedEntities.add(tp)


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((display_wight, display_height))
    pygame.display.set_caption("Angel dash")

    bg = pygame.image.load("img/bg.jpg")

    # Загрузка и воспроизведение фоновой музыки
    pygame.mixer.music.load("tilesets/measik/Neon_Genesis_Evangelion_-_Opening_63868527.ogg")
    pygame.mixer.music.play(-1)

    left = right = False
    up = False

    loadLevel()
    hero = Player(playerX, playerY)
    entities.add(hero)

    total_level_width = len(level[0]) * PLATFORM_WIDTH
    total_level_height = len(level) * PLATFORM_HEIGHT


    # Инициализация камеры с правильными размерами уровня
    camera = Camera(camera_configure, total_level_width, total_level_height)

    timer = pygame.time.Clock()

    x = y = 0
    for row in level:
        for col in row:
            if col == "-":
                pf = Platform(x, y)
                entities.add(pf)
                platforms.append(pf)
            if col == "*":
                bd = BlockDie(x, y)
                entities.add(bd)
                platforms.append(bd)
            x += PLATFORM_WIDTH
        y += PLATFORM_HEIGHT
        x = 0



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
            elif e.type == KEYUP:
                if e.key == K_LEFT:
                    left = False
                elif e.key == K_RIGHT:
                    right = False
                elif e.key == K_UP:
                    up = False


        hero.update(left, right, up, platforms)

        camera.update(hero)
        animatedEntities.update()
        screen.blit(bg, (0, 0))
        for e in entities:
            screen.blit(e.image, camera.apply(e))

        timer.tick(60)

        pygame.display.flip()



    pygame.quit()

if __name__ == "__main__":
    main()