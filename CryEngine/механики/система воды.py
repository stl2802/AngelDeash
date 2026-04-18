import pygame
import sys
import random
import math

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 800, 600
BLOCK_SIZE = 20
GRAVITY = 0.5
ELASTICITY = 0.7  # Коэффициент упругости
DAMPING = 0.9    # Коэффициент амортизации
MAX_BOUNCES = 3  # Максимальное количество отскоков
DISAPPEAR_TIME = 5000  # Время исчезновения в миллисекундах (5 секунд)
SPAWN_INTERVAL = 10  # Интервал спавна новых блоков в миллисекундах (1 секунда)
ROTATION_SPEED = 0  # Скорость вращения потока

# Цвета
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Класс блока воды
class WaterBlock:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)  # Начальная горизонтальная скорость
        self.vy = 0  # Скорость по вертикали
        self.bounces = 0  # Счетчик отскоков
        self.spawn_time = pygame.time.get_ticks()  # Время спавна блока
        self.visible = True  # Флаг видимости блока

    def update(self):
        if not self.visible:
            return

        # Применение гравитации
        self.vy += GRAVITY

        # Обновление позиции
        self.x += self.vx
        self.y += self.vy

        # Ограничение блока в пределах экрана
        if self.y + BLOCK_SIZE > HEIGHT:
            self.y = HEIGHT - BLOCK_SIZE
            self.vy = -self.vy * ELASTICITY  # Отскок с упругостью
            self.vy *= DAMPING  # Амортизация
            self.bounces += 1  # Увеличиваем счетчик отскоков

        # Ограничение горизонтального движения
        if self.x < 0 or self.x + BLOCK_SIZE > WIDTH:
            self.vx = -self.vx

    def draw(self, screen):
        if self.visible:
            pygame.draw.rect(screen, BLUE, (self.x, self.y, BLOCK_SIZE, BLOCK_SIZE))

    def should_disappear(self):
        current_time = pygame.time.get_ticks()
        return current_time - self.spawn_time >= DISAPPEAR_TIME

# Класс потока воды
class WaterStream:
    def __init__(self, center_x, center_y):
        self.center_x = center_x
        self.center_y = center_y
        self.rotation_angle = 0
        self.water_blocks = []
        self.last_spawn_time = pygame.time.get_ticks()

    def update(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_spawn_time >= SPAWN_INTERVAL:
            # Вычисляем позицию спавна блока вокруг центра потока
            spawn_x = self.center_x + 50 * math.cos(self.rotation_angle)
            spawn_y = self.center_y + 50 * math.sin(self.rotation_angle)
            self.water_blocks.append(WaterBlock(spawn_x, spawn_y))
            self.last_spawn_time = current_time
            self.rotation_angle += ROTATION_SPEED

        # Обновление блоков воды
        for block in self.water_blocks:
            block.update()

            # Ограничение количества отскоков
            if block.bounces >= MAX_BOUNCES:
                block.vy = 0  # Останавливаем падение
                block.vx = 0  # Останавливаем горизонтальное движение

            # Проверка на исчезновение блока
            if block.should_disappear():
                block.visible = False  # Скрываем блок

        # Удаление невидимых блоков
        self.water_blocks = [block for block in self.water_blocks if block.visible]

    def draw(self, screen):
        for block in self.water_blocks:
            block.draw(screen)

# Основной класс игры
class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Water Stream Simulation")
        self.water_streams = []
        self.clock = pygame.time.Clock()

    def add_water_stream(self, center_x, center_y):
        self.water_streams.append(WaterStream(center_x, center_y))

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Обновление потоков воды
            for stream in self.water_streams:
                stream.update()

            # Отрисовка
            self.screen.fill(BLACK)
            for stream in self.water_streams:
                stream.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()

# Создание и запуск игры
game = Game()
game.add_water_stream(WIDTH // 2, HEIGHT // 2)
game.run()