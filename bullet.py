import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Bullet fired upward"""
    # گلوله ای که سمت بالا می رود

    def __init__(self, settings, screen, ship):
        super().__init__()
        self.screen = screen
        self.rect = pygame.Rect(
            0, 0,
            settings.bullet_width,
            settings.bullet_height
        )
        self.rect.midtop = ship.rect.midtop
        self.y = float(self.rect.y)
        self.speed = settings.bullet_speed
        self.color = settings.bullet_color

    def update(self):
        self.y -= self.speed
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
