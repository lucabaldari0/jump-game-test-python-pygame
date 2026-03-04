import pygame
import random
from settings import *
from player import Player
from platform import generate_platforms

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jump game test Python")
clock = pygame.time.Clock()

player = Player()
platforms = generate_platforms()
player.jump()

score = 0
running = True

font = pygame.font.SysFont(None, 30)

while running:
    clock.tick(FPS)
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.move(keys)
    player.apply_gravity()

    for platform in platforms:
        if player.rect.colliderect(platform.rect) and player.velocity_y > 0:
            if player.rect.bottom <= platform.rect.bottom:
                player.jump()
                if not platform.counted:
                    score += 1
                    platform.counted = True

    if player.rect.top < HEIGHT // 3:
        scroll_amount = abs(player.velocity_y)
        player.rect.y += scroll_amount
        for platform in platforms:
            platform.rect.y += scroll_amount

    for platform in platforms:
        if platform.rect.top > HEIGHT:
            platform.rect.y = random.randint(-20, 0)
            platform.rect.x = random.randint(0, WIDTH - PLATFORM_WIDTH)
            platform.counted = False

    if player.rect.top > HEIGHT:
        running = False

    player.draw(screen)
    for platform in platforms:
        platform.draw(screen)

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
