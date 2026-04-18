import pygame


class StunController:
    def __init__(self):
        self._stunned = False
        self._stun_end = 0
        self._queue = []       # [(duration_ms, callback), ...]
        self._phase = 0

    def stun(self, duration, callback=None):
        """Заблокировать управление на duration мс. callback вызовется когда стан снимется."""
        self._stunned = True
        self._stun_end = pygame.time.get_ticks() + duration
        self._callback = callback

    def stun_sequence(self, *steps):
        """
        Цепочка станов. Каждый step — (duration_ms, callback) или просто duration_ms.
        Пример:
            stun.stun_sequence(
                4000,
                (0, lambda: delete_platforms()),
                4000,
            )
        """
        self._queue = []
        for step in steps:
            if isinstance(step, (int, float)):
                self._queue.append((int(step), None))
            else:
                self._queue.append((int(step[0]), step[1]))
        self._phase = 0
        self._run_next()

    def _run_next(self):
        if self._phase >= len(self._queue):
            return
        duration, callback = self._queue[self._phase]
        if callback:
            callback()
        if duration > 0:
            self._stunned = True
            self._stun_end = pygame.time.get_ticks() + duration
        else:
            self._phase += 1
            self._run_next()

    def is_stunned(self):
        return self._stunned

    def update(self):
        """Вызывать каждый кадр."""
        if not self._stunned:
            return
        if pygame.time.get_ticks() >= self._stun_end:
            self._stunned = False
            self._phase += 1
            if self._phase < len(self._queue):
                self._run_next()

    def filter_input(self, left, right, up):
        """Передай сюда флаги ввода — вернёт (left, right, up) обнулённые если стан активен."""
        if self._stunned:
            return False, False, False
        return left, right, up
