import pygame
import random
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 10
        self.speedx = 0

    def update(self):
        self.speedx = 0
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_LEFT]:
            self.speedx = -PLAYER_SPEED
        if keystate[pygame.K_RIGHT]:
            self.speedx = PLAYER_SPEED
        
        self.rect.x += self.speedx
        
        # Limites da tela
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.left < 0:
            self.rect.left = 0

    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        return bullet


class Asteroid(pygame.sprite.Sprite):
    def __init__(self, speed_modifier=0):
        super().__init__()
        size = random.randint(ASTEROID_SIZE_MIN, ASTEROID_SIZE_MAX)
        self.image = pygame.Surface((size, size))
        self.image.fill(random.choice(VIBRANT_COLORS))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(-100, -40)
        self.speedy = random.randint(ASTEROID_SPEED_MIN, ASTEROID_SPEED_MAX) + speed_modifier

    def update(self):
        self.rect.y += self.speedy
        # Note: A lógica para remover se passar do final da tela será feita no main, 
        # pois lá nós vamos avaliar a condição de Game Over.
        # Mas vamos definir um método de verificar se passou do limite para não vazar memória
        # caso não dê game over, se quisermos que eles simplesmente sumam. 
        # No nosso caso o Game Over deve ocorrer.


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((BULLET_WIDTH, BULLET_HEIGHT))
        self.image.fill(BULLET_COLOR)
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = BULLET_SPEED

    def update(self):
        self.rect.y += self.speedy
        # Se passar da tela (topo), remover
        if self.rect.bottom < 0:
            self.kill()
