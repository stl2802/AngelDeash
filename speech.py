import pygame


class SpeechBubble:
    def __init__(self, owner, font=None, color=(255, 255, 255), bg_color=(0, 0, 0, 180), padding=6, offset_y=10):
        """
        owner     — спрайт над которым висит надпись (должен иметь .rect)
        font      — pygame.font.Font, если None создаётся дефолтный
        color     — цвет текста
        bg_color  — цвет фона пузыря (RGBA)
        padding   — отступ текста внутри пузыря
        offset_y  — отступ пузыря над головой персонажа
        """
        self.owner = owner
        self.font = font or pygame.font.SysFont('Arial', 14)
        self.color = color
        self.bg_color = bg_color
        self.padding = padding
        self.offset_y = offset_y

        self._text = ''
        self._visible = False
        self._start_time = 0
        self._duration = 0          # 0 = бесконечно

    def show(self, text, duration=0):
        """Показать надпись. duration в миллисекундах, 0 = не скрывать автоматически."""
        self._text = text
        self._visible = True
        self._start_time = pygame.time.get_ticks()
        self._duration = duration

    def hide(self):
        self._visible = False

    def is_visible(self):
        return self._visible

    def update(self):
        """Вызывать каждый кадр — проверяет истёк ли таймер."""
        if self._visible and self._duration > 0:
            if pygame.time.get_ticks() - self._start_time >= self._duration:
                self._visible = False

    def draw(self, screen, camera=None):
        """
        screen — pygame.Surface
        camera — объект камеры с методом apply(sprite), если None рисует без сдвига
        """
        if not self._visible or not self._text:
            return

        text_surf = self.font.render(self._text, True, self.color)
        tw, th = text_surf.get_size()
        p = self.padding

        # позиция владельца с учётом камеры
        if camera:
            owner_rect = camera.apply(self.owner)
        else:
            owner_rect = self.owner.rect

        bx = owner_rect.centerx - tw // 2 - p
        by = owner_rect.top - th - p * 2 - self.offset_y

        # фон пузыря
        bg_surf = pygame.Surface((tw + p * 2, th + p * 2), pygame.SRCALPHA)
        bg_surf.fill(self.bg_color)

        # хвостик треугольник
        tail_h = 6
        tail_surf = pygame.Surface((10, tail_h), pygame.SRCALPHA)
        pygame.draw.polygon(tail_surf, self.bg_color, [(0, 0), (10, 0), (5, tail_h)])

        screen.blit(bg_surf, (bx, by))
        screen.blit(tail_surf, (owner_rect.centerx - 5, by + th + p * 2))
        screen.blit(text_surf, (bx + p, by + p))
