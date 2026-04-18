import random
import pygame
import pytmx

from config import display_wight, display_height, startkordx, startkordy
from player import Player, UI
from manster import Monster
from platform import Platform, BlockDie, BlockTeleport, BlockStorege, BlockExit
from camera import Camera, camera_configure
from speech import SpeechBubble
from stun import StunController


class GameEngine:
    def __init__(self, screen, bg = "tilesets/map/backgrounds/efd1b583bf12df4eafe0ae3bc738659eb8c64f28.png"):
        self.screen = screen
        self.viewport = pygame.Surface((display_wight, display_height))
        self.bg = pygame.image.load(bg).convert()

        self.entities = pygame.sprite.Group()
        self.platforms = []
        self.platforms_delete = []
        self.animated_entities = pygame.sprite.Group()
        self.monsters = pygame.sprite.Group()
        self.exits = pygame.sprite.Group()
        self.bubbles = []

        self.hero = None
        self.ui = None
        self.camera = None
        self.stun = StunController()

        self.left = self.right = self.up = False
        self.running = False

        self.on_init = None
        self.on_update = None
        self.on_draw = None
        self.next_level = None

    def load_level(self, tmx_path):
        try:
            tmx_data = pytmx.load_pygame(tmx_path)
        except Exception as e:
            print(f"Ошибка загрузки уровня: {e}")
            return False

        level_width = tmx_data.width * tmx_data.tilewidth
        level_height = tmx_data.height * tmx_data.tileheight
        self.camera = Camera(camera_configure, level_width, level_height)

        start_pos = None

        for layer in tmx_data.visible_layers:
            if not isinstance(layer, pytmx.TiledTileLayer):
                continue
            for x, y, gid in layer:
                if gid == 0:
                    continue
                tx = x * tmx_data.tilewidth
                ty = y * tmx_data.tileheight

                if layer.name == "platforms":
                    pf = Platform(tx, ty)
                    self.entities.add(pf)
                    self.platforms.append(pf)

                elif layer.name == "start":
                    start_pos = (tx, ty)

                elif layer.name == "danger":
                    bd = BlockDie(tx, ty)
                    self.entities.add(bd)
                    self.platforms.append(bd)

                elif layer.name == "teleport":
                    tp = BlockTeleport(tx, ty, 259, 384)
                    self.animated_entities.add(tp)
                    self.entities.add(tp)
                    self.platforms.append(tp)

                elif layer.name == "chest":
                    ch = BlockStorege(tx, ty, random.choice(['defer', 'run', 'atack']))
                    self.entities.add(ch)
                    self.platforms.append(ch)
                    self.animated_entities.add(ch)

                elif layer.name == "platforms_delete":
                    pf = Platform(tx, ty)
                    self.entities.add(pf)
                    self.platforms.append(pf)
                    self.platforms_delete.append(pf)

                elif layer.name == "exit":
                    ex = BlockExit(tx, ty)
                    self.entities.add(ex)
                    self.animated_entities.add(ex)
                    self.exits.add(ex)

                elif layer.name == "monster":
                    m = Monster(20, 1, 1, 50, tx, ty)
                    self.entities.add(m)
                    self.monsters.add(m)

        if start_pos is None:
            start_pos = (startkordx, startkordy)

        self.hero = Player(start_pos[0], start_pos[1])
        self.entities.add(self.hero)

        font_ui = pygame.font.SysFont('Arial', 16)
        self.ui = UI(self.viewport, font_ui, self.hero)

        return True

    def delete_platforms_delete(self):
        for pf in list(self.platforms_delete):
            if pf in self.platforms:
                self.platforms.remove(pf)
            pf.kill()
        self.platforms_delete.clear()

    def transition(self, next_level_fn, duration=5000):
        start = pygame.time.get_ticks()
        clock = pygame.time.Clock()
        while pygame.time.get_ticks() - start < duration:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    return
            self.screen.fill((0, 0, 0))
            pygame.display.flip()
            clock.tick(60)
        self.running = False
        if next_level_fn:
            next_level_fn(self.screen)

    def add_bubble(self, bubble):
        self.bubbles.append(bubble)

    def make_bubble(self, owner, color=(255, 255, 255)):
        font = pygame.font.SysFont('Arial', 14)
        b = SpeechBubble(owner, font=font, color=color)
        self.add_bubble(b)
        return b

    def run(self):
        if self.on_init:
            self.on_init(self)

        timer = pygame.time.Clock()
        self.running = True

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    if not self.stun.is_stunned():
                        if event.key == pygame.K_LEFT:
                            self.left = True
                        elif event.key == pygame.K_RIGHT:
                            self.right = True
                        elif event.key == pygame.K_UP:
                            self.up = True
                        elif event.key == pygame.K_SPACE:
                            t = pygame.time.get_ticks()
                            target = next(iter(self.monsters), None)
                            if target:
                                self.hero.try_attack(t, target)
                        elif event.key == pygame.K_e:
                            t = pygame.time.get_ticks()
                            self.hero.try_dash(t, self.monsters)
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.left = False
                    elif event.key == pygame.K_RIGHT:
                        self.right = False
                    elif event.key == pygame.K_UP:
                        self.up = False

            self.stun.update()
            left, right, up = self.stun.filter_input(self.left, self.right, self.up)

            if self.on_update:
                self.on_update(self)

            self.hero.update(left, right, up, self.platforms)
            self.camera.update(self.hero)
            self.animated_entities.update()

            for monster in self.monsters:
                monster.update_player_position(self.hero.rect.x, self.hero.rect.y)
                monster.update(self.platforms)
                if monster.is_player_in_range(self.hero):
                    monster.try_attack(pygame.time.get_ticks(), self.hero)

            for ex in self.exits:
                if not ex.triggered and self.hero.rect.colliderect(ex.rect):
                    ex.triggered = True
                    self.transition(self.next_level)

            # рендер
            self.viewport.fill((0, 0, 0))
            bg_x = self.camera.state.x % self.bg.get_width() - self.bg.get_width()
            bg_y = self.camera.state.y % self.bg.get_height() - self.bg.get_height()
            for x in range(bg_x, display_wight, self.bg.get_width()):
                for y in range(bg_y, display_height, self.bg.get_height()):
                    self.viewport.blit(self.bg, (x, y))
            for e in self.entities:
                self.viewport.blit(e.image, self.camera.apply(e))

            self.ui.draw()

            for b in self.bubbles:
                b.update()
                b.draw(self.viewport, self.camera)

            if self.on_draw:
                self.on_draw(self)

            font_dbg = pygame.font.SysFont('Arial', 16)
            for i, text in enumerate([
                f"Hero: ({self.hero.rect.x}, {self.hero.rect.y})",
                f"Camera: ({self.camera.state.x}, {self.camera.state.y})",
                f"Platforms: {len(self.platforms)}"
            ]):
                self.viewport.blit(font_dbg.render(text, True, (255, 255, 255)), (10, 10 + i * 20))

            scaled = pygame.transform.scale(self.viewport, self.screen.get_size())
            self.screen.blit(scaled, (0, 0))
            pygame.display.flip()
            timer.tick(60)
