#displey
display_wight = 500
display_height = 500

#camera

#platform
PLATFORM_WIDTH = 32
PLATFORM_HEIGHT = 32
PLATFORM_COLOR = "#FF6262"

#player
startkordx = 250
startkordy = display_height - 150
MOVE_SPEED = 7
wight = 64  # Ширина спрайта
height = 64  # Высота спрайта
COLOR =  "#888888"
# player dash
MOVE_EXTRA_SPEED = 2.5
ANIMATION_SUPER_SPEED_DELAY = 0.05

#player_anim
ANIMATION_DELAY = 270 # скорость смены кадров

ANIMATION_RIGHT = [('tilesets/hero/DarkSamurai (64x64)_15.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_16.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_17.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_18.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_19.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_20.png'),
                   ('tilesets/hero/DarkSamurai (64x64)_21.png'),
                   ('tilesets/hero/DarkSamurai (64x64)_22.png')]

ANIMATION_LEFT = [('tilesets/hero/DarkSamurai (64x64)_15.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_16.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_17.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_18.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_19.png'),
                  ('tilesets/hero/DarkSamurai (64x64)_20.png'),
                   ('tilesets/hero/DarkSamurai (64x64)_21.png'),
                   ('tilesets/hero/DarkSamurai (64x64)_22.png')]

ANIMATION_JUMP_LEFT = [('tilesets/hero/DarkSamurai (64x64)_57.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_58.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_60.png', 270)]

ANIMATION_JUMP_RIGHT = [('tilesets/hero/DarkSamurai (64x64)_57.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_58.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_60.png', 270)]

ANIMATION_JUMP = [('tilesets/hero/DarkSamurai (64x64)_1.png', 100),
                  ("tilesets/hero/DarkSamurai (64x64)_2.png", 100),
                  ('tilesets/hero/DarkSamurai (64x64)_3.png', 100),
                  ('tilesets/hero/DarkSamurai (64x64)_4.png', 100),
                  ('tilesets/hero/DarkSamurai (64x64)_5.png', 100),
                  ('tilesets/hero/DarkSamurai (64x64)_6.png', 100),
                  ('tilesets/hero/DarkSamurai (64x64)_7.png', 100),
                  ('tilesets/hero/DarkSamurai (64x64)_8.png', 100)]

ANIMATION_STAY = [('tilesets/hero/DarkSamurai (64x64)_1.png', 270),
                  ("tilesets/hero/DarkSamurai (64x64)_2.png", 270),
                  ('tilesets/hero/DarkSamurai (64x64)_3.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_4.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_5.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_6.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_7.png', 270),
                  ('tilesets/hero/DarkSamurai (64x64)_8.png', 270),]

#gravitation
JUMP_POWER = 7
GRAVITY = 0.35 # Сила, которая будет тянуть нас вниз