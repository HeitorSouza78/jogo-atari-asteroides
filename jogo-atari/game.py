import pygame
import sys
import random
from settings import *
from sprites import Player, Asteroid, Bullet

# Inicialização
pygame.init()
pygame.mixer.init() # Para o caso de usarmos sons futuramente
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jogo Atari - Asteroides")
clock = pygame.time.Clock()

font_name = pygame.font.match_font('arial')

def draw_text(surf, text, size, x, y):
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, WHITE)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (x, y)
    surf.blit(text_surface, text_rect)

def draw_game_over(surf, score):
    surf.fill(BLACK)
    draw_text(surf, "GAME OVER", 64, WIDTH / 2 - 170, HEIGHT / 4)
    draw_text(surf, f"Pontuação: {score}", 30, WIDTH / 2 - 80, HEIGHT / 2)
    draw_text(surf, "Pressione qualquer tecla para sair", 20, WIDTH / 2 - 150, HEIGHT * 3 / 4)
    pygame.display.flip()
    
    waiting = True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False
                pygame.quit()
                sys.exit()

def main():
    # Grupos de sprites
    all_sprites = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    player = Player()
    all_sprites.add(player)

    score = 0
    running = True
    spawn_timer = 0

    while running:
        clock.tick(FPS)

        # 1. Processamento de Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullet = player.shoot()
                    all_sprites.add(bullet)
                    bullets.add(bullet)

        # Dificuldade progressiva baseada na pontuação
        speed_modifier = score // 50  # A cada 50 pontos, os novos asteroides ficam mais rápidos
        current_spawn_rate = max(15, SPAWN_RATE - (score // 30) * 5) # Diminui o tempo de spawn (mais asteroides)

        # Spawner de asteroides
        spawn_timer += 1
        if spawn_timer >= current_spawn_rate:
            spawn_timer = 0
            asteroid = Asteroid(speed_modifier=speed_modifier)
            all_sprites.add(asteroid)
            asteroids.add(asteroid)

        # 2. Atualização
        all_sprites.update()

        # Checar colisão: Tiro e Asteroide
        hits = pygame.sprite.groupcollide(asteroids, bullets, True, True)
        for hit in hits:
            score += 10 # 10 pontos por asteroide destruído

        # Checar colisão: Jogador e Asteroide
        hits = pygame.sprite.spritecollide(player, asteroids, False)
        if hits:
            running = False # Game Over

        # Checar se asteroide passou da tela pelo fundo
        for ast in asteroids:
            if ast.rect.top > HEIGHT:
                running = False # Game Over
                break

        if not running:
            break

        # 3. Desenho (Renderização)
        screen.fill(BLACK)
        all_sprites.draw(screen)
        draw_text(screen, f"Score: {score}", 24, 10, 10)

        pygame.display.flip()

    draw_game_over(screen, score)

if __name__ == "__main__":
    main()
