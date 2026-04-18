import pygame
import sys
from main import main
from config import background_layers, WINDOW_WIDTH, WINDOW_HEIGHT

# Инициализация Pygame
pygame.init()
timer = pygame.time.Clock()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Angel Deash')

# Определение цветов
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)

# Инициализация шрифта
pygame.font.init()
font = pygame.font.Font(None, 74)  # Основной шрифт для заголовка
button_font = pygame.font.Font(None, 50)  # Шрифт для кнопок


background_layers_lod = []
for i in background_layers:
    print(i)
    background_layers_lod.append(pygame.image.load(i).convert_alpha())

class ParallaxLayer:
    def __init__(self, image, speed):
        self.image = pygame.transform.scale(image, (WINDOW_WIDTH, WINDOW_HEIGHT))
        self.speed = speed
        self.width = WINDOW_WIDTH
        self.x1 = 0
        self.x2 = self.width

    def update(self):
        self.x1 -= self.speed
        self.x2 -= self.speed
        if self.x1 <= -self.width:
            self.x1 = self.x2 + self.width
        if self.x2 <= -self.width:
            self.x2 = self.x1 + self.width

    def draw(self, surface):
        surface.blit(self.image, (self.x1, 0))
        surface.blit(self.image, (self.x2, 0))

layer1_a = ParallaxLayer(background_layers_lod[4], speed=0.2)
layer1_b = ParallaxLayer(background_layers_lod[4], speed=0.2)
layer1_b.x1 = layer1_a.width  # расположить за первым
layer1_b.x2 = layer1_a.width

layer2 = ParallaxLayer(background_layers_lod[3], speed=0.4)
layer3 = ParallaxLayer(background_layers_lod[2], speed=0.6)
layer4 = ParallaxLayer(background_layers_lod[1], speed=0.6)
layer5 = ParallaxLayer(background_layers_lod[0], speed=0.6)
layers = [layer1_a, layer2, layer3, layer4, layer5]


def draw_text(surface, text, font, color, x, y):
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))

def draw_button(surface, text, font, color, rect, border_color):
    pygame.draw.rect(surface, border_color, rect, 2)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=rect.center)
    surface.blit(text_surface, text_rect)

def show_menu():
    menu = True
    while menu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if start_button.collidepoint(mouse_x, mouse_y):
                    print("Start Game clicked")
                    menu = False  # Выход из меню
                elif quit_button.collidepoint(mouse_x, mouse_y):
                    pygame.quit()
                    sys.exit()

        # сначала фон
        for layer in layers:
            layer.update()
            layer.draw(window)

        # потом текст и кнопки поверх
        draw_text(window, 'Engel Deash', font, WHITE, WINDOW_WIDTH // 2 - 150, 100)

        start_button = pygame.Rect(WINDOW_WIDTH // 2 - 110, 250, 230, 60)
        quit_button = pygame.Rect(WINDOW_WIDTH // 2 - 100, 350, 200, 50)

        draw_button(window, 'Начать игру', button_font, WHITE, start_button, WHITE)
        draw_button(window, 'Выйти', button_font, WHITE, quit_button, WHITE)

        pygame.display.update()
        timer.tick(60)

def main_game():
    main()

def main_():
    show_menu()
    main_game()

if __name__ == "__main__":
    main_()