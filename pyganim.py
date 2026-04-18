from pygame import image, time
from config import ANIMATION_DELAY


class PygAnimation:
    def __init__(self, frames):
        self._frames = []
        self._delays = []
        for f in frames:
            if isinstance(f, tuple):
                path, delay = f
            else:
                path, delay = f, ANIMATION_DELAY
            if isinstance(path, str):
                img = image.load(path).convert_alpha()
            else:
                img = path
            self._frames.append(img)
            self._delays.append(delay)
        self._current = 0
        self._elapsed = 0
        self._playing = False
        self._finished = False
        self._loop = True
        self._last_time = None

    def play(self, loop=True):
        self._playing = True
        self._loop = loop
        self._finished = False

    def isFinished(self):
        return self._finished

    def blit(self, surface, pos):
        if not self._frames:
            return
        now = time.get_ticks()
        if self._last_time is None:
            self._last_time = now
        dt = now - self._last_time
        self._last_time = now
        if self._playing:
            self._elapsed += dt
            while self._elapsed >= self._delays[self._current]:
                self._elapsed -= self._delays[self._current]
                self._current += 1
                if self._current >= len(self._frames):
                    if self._loop:
                        self._current = 0
                    else:
                        self._current = len(self._frames) - 1
                        self._finished = True
                        self._playing = False
                        break
        surface.blit(self._frames[self._current], pos)
