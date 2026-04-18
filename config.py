#displey
display_wight = 500
display_height = 500

#Menu
background_layers = [
    'tilesets/backgraunds/TopLayer.png',
    'tilesets/backgraunds/Light.png',
    'tilesets/backgraunds/MiddleLayer.png',
    'tilesets/backgraunds/DownLayer.png',
    'tilesets/backgraunds/Sky.png',
]

#platform
PLATFORM_WIDTH = 32
PLATFORM_HEIGHT = 32
PLATFORM_COLOR = "#FF6262"

#player
startkordx = 250
startkordy = display_height - 150
MOVE_SPEED = 7
ATACK = 5
wight = 22
height = 32
COLOR = "#888888"

ANIMATION_DELAY = 270
ANIMATION_DELAY_monster = 120

# player dash
MOVE_EXTRA_SPEED = 2.5
ANIMATION_SUPER_SPEED_DELAY = 0.05

#player_anim
ANIMATION_RIGHT = [
    'tilesets/hero/DarkSamurai (64x64)_15.png',
    'tilesets/hero/DarkSamurai (64x64)_16.png',
    'tilesets/hero/DarkSamurai (64x64)_17.png',
    'tilesets/hero/DarkSamurai (64x64)_18.png',
    'tilesets/hero/DarkSamurai (64x64)_19.png',
    'tilesets/hero/DarkSamurai (64x64)_20.png',
    'tilesets/hero/DarkSamurai (64x64)_21.png',
    'tilesets/hero/DarkSamurai (64x64)_22.png',
]

ANIMATION_LEFT = [
    'tilesets/hero/DarkSamurai (64x64)_15.png',
    'tilesets/hero/DarkSamurai (64x64)_16.png',
    'tilesets/hero/DarkSamurai (64x64)_17.png',
    'tilesets/hero/DarkSamurai (64x64)_18.png',
    'tilesets/hero/DarkSamurai (64x64)_19.png',
    'tilesets/hero/DarkSamurai (64x64)_20.png',
    'tilesets/hero/DarkSamurai (64x64)_21.png',
    'tilesets/hero/DarkSamurai (64x64)_22.png',
]

ANIMATION_JUMP_LEFT = [
    ('tilesets/hero/DarkSamurai (64x64)_57.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_58.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_60.png', 270),
]

ANIMATION_JUMP_RIGHT = [
    ('tilesets/hero/DarkSamurai (64x64)_57.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_58.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_59.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_60.png', 270),
]

ANIMATION_JUMP = [
    ('tilesets/hero/DarkSamurai (64x64)_1.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_2.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_3.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_4.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_5.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_6.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_7.png', 100),
    ('tilesets/hero/DarkSamurai (64x64)_8.png', 100),
]

ANIMATION_STAY = [
    ('tilesets/hero/DarkSamurai (64x64)_1.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_2.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_3.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_4.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_5.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_6.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_7.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_8.png', 270),
]

ANIMATION_ATACK = [
    ('tilesets/hero/DarkSamurai (64x64)_43.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_44.png', 270),
    ('tilesets/hero/DarkSamurai (64x64)_45.png', 270),
]

#monsters
ANIMATION_MONSTER_runner = [[], [], [], [], []]

for i in range(1, 9):
    ANIMATION_MONSTER_runner[0].append(f"tilesets/monsters/negr_no_drugoi/goleft/{i} (Пользовательское).png")
for i in range(24, 29):
    ANIMATION_MONSTER_runner[1].append(f"tilesets/monsters/negr_no_drugoi/goleft/{i} (Пользовательское).png")
for i in range(47, 58):
    ANIMATION_MONSTER_runner[3].append(f"tilesets/monsters/negr_no_drugoi/goleft/{i} (Пользовательское).png")
for i in range(70, 74):
    ANIMATION_MONSTER_runner[4].append(f"tilesets/monsters/negr_no_drugoi/goleft/{i} (Пользовательское).png")

#chest
TEXTURE_CHEST_CLOSE = 'tilesets/map/Animated Chests/tile/Chests_1.png'
TEXTURE_CHEST_OPEN = 'tilesets/map/Animated Chests/tile/Chests_10.png'
ANIMATION_PLATFORM_DEFOULTCHEST = [
    f"tilesets/map/Animated Chests/tile/Chests_{i}.png" for i in range(1, 9)
]

#gravitation
JUMP_POWER = 10
GRAVITY = 0.35

# размер окна
# только квадратные — без артефактов (viewport 500x500 = 1:1)
WINDOW_SIZES = [
    (500, 500),
    (600, 600),
    (700, 700),
    (800, 800),
    (900, 900),
    (1000, 1000),
    (1080, 1080),
]
WINDOW_WIDTH, WINDOW_HEIGHT = WINDOW_SIZES[1]  # меняй индекс для выбора размера
