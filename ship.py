import pygame


class Ship:
    """Player ship at bottom center"""
    # سفینه بازیکن در پایین صفحه

    def __init__(self, settings, screen):
        self.settings = settings
        self.screen = screen

        self.screen_rect = screen.get_rect()
        self.image = pygame.Surface((50, 35))
        self.image.fill((120, 180, 255))
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom

        self.x = float(self.rect.x)
        self.moving_left = False
        self.moving_right = False

    def update(self):
        """Move ship left/right within screen bounds"""
        # حرکت افقی سفینه داخل محدودیت های صفحه
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self):
        self.screen.blit(self.image, self.rect)
