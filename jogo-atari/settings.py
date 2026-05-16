# settings.py

# Resolução da tela
WIDTH = 800
HEIGHT = 600
FPS = 60

# Cores Básicas (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)

# Cores Vibrantes (Magma / Rainbow / Neon)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
LIME = (50, 255, 50)
ORANGE = (255, 128, 0)
CRIMSON = (220, 20, 60)
GOLD = (255, 215, 0)
PURPLE = (128, 0, 128)
HOT_PINK = (255, 105, 180)

VIBRANT_COLORS = [CYAN, MAGENTA, LIME, ORANGE, CRIMSON, GOLD, PURPLE, HOT_PINK]

# Configurações do Jogador
PLAYER_SPEED = 8
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 40
PLAYER_COLOR = CYAN

# Configurações do Projétil
BULLET_SPEED = -10  # Sobe na tela (y negativo)
BULLET_WIDTH = 5
BULLET_HEIGHT = 15
BULLET_COLOR = MAGENTA

# Configurações do Asteroide
# Deixando o jogo mais lento no início para facilitar
ASTEROID_SPEED_MIN = 1
ASTEROID_SPEED_MAX = 4
ASTEROID_SIZE_MIN = 20
ASTEROID_SIZE_MAX = 60
SPAWN_RATE = 60  # Maior = asteroides demoram mais para aparecer inicialmente
