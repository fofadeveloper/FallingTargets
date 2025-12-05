import pygame
from pygame.sprite import Sprite


class Target(Sprite):
    """Enemy falling from the top"""
    # دشمنی که از بالا سقوط می کند

    def __init__(self, settings, screen):
        super().__init__()
        self.screen = screen
        self.rect = pygame.Rect(
            0, 0,
            settings.target_width,
            settings.target_height
        )
        self.rect.x = self.rect.width + 20
        self.rect.y = 0
        self.y = float(self.rect.y)
        self.speed = settings.target_speed

    def update(self):
        self.y += self.speed
        self.rect.y = self.y

    def draw_target(self):
        pygame.draw.rect(self.screen, (80, 255, 120), self.rect)
