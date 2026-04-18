def init(engine):
    engine.load_level("levels/first_real.tmx")  # замени на свой tmx когда будет готов


def run(screen):
    from game import GameEngine
    engine = GameEngine(screen)
    engine.on_init = init
    engine.next_level = None
    engine.run()
