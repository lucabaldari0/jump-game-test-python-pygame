import pygame
from settings import *

class Player:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT - 80, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.velocity_y = 0

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += 5

    def apply_gravity(self):
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

    def jump(self):
        self.velocity_y = JUMP_STRENGTH

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 200, 0), self.rect)
