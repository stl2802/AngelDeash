"""
Логика первого уровня: катсцена открытия комнаты.

Структура уровня:
  - персонаж заперт в комнате (слой platforms_delete)
  - 4 секунды стан → стена исчезает → ещё 4 секунды стан → свобода
"""


def init(engine):
    engine.load_level("levels/first_real.tmx")

    hero_bubble = engine.make_bubble(engine.hero)
    hero_bubble.show("Что происходит...", duration=3000)

    def delete_walls():
        engine.delete_platforms_delete()
        hero_bubble.show("Выход открыт!", duration=3000)

    engine.stun.stun_sequence(
        4000,
        (0, delete_walls),
        4000,
    )


def run(screen):
    """Точка входа — вызывается из main.py."""
    from game import GameEngine
    engine = GameEngine(screen)
    engine.on_init = init
    engine.next_level = run   # пока следующий уровень = этот же (заглушка)
    engine.run()
