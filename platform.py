import pygame
import random
from settings import *

class Platform:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT)
        self.counted = False

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 0, 0), self.rect)

def generate_platforms():
    platforms = []

    start_platform = Platform(WIDTH // 2 - PLATFORM_WIDTH // 2, HEIGHT - 50)
    platforms.append(start_platform)

    gap = HEIGHT // PLATFORM_COUNT

    for i in range(1, PLATFORM_COUNT):
        x = random.randint(0, WIDTH - PLATFORM_WIDTH)
        y = HEIGHT - 50 - i * gap
        platforms.append(Platform(x, y))

    return platforms
