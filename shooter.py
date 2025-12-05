import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from target import Target
import random   # برای انتخاب مکان تصادفی دشمن


def run_game():
    pygame.init()
    settings = Settings()
    screen = pygame.display.set_mode(
        (settings.screen_width, settings.screen_height)
    )
    pygame.display.set_caption("Falling Targets Shooter")

    ship = Ship(settings, screen)
    bullets = pygame.sprite.Group()
    targets = pygame.sprite.Group()

    clock = pygame.time.Clock()

    # --------------------
    # Main loop
    # --------------------
    while True:
        # ---- Events ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    ship.moving_left = True
                elif event.key == pygame.K_RIGHT:
                    ship.moving_right = True
                elif event.key == pygame.K_SPACE:
                    bullets.add(Bullet(settings, screen, ship))
                elif event.key == pygame.K_q:
                    sys.exit()

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    ship.moving_left = False
                elif event.key == pygame.K_RIGHT:
                    ship.moving_right = False

        # ---- Update ----
        ship.update()
        bullets.update()
        targets.update()

        # Remove bullets off-screen
        for b in bullets.copy():
            if b.rect.bottom < 0:
                bullets.remove(b)

        # Randomly create new falling targets
        if random.randint(1, 35) == 1:
            t = Target(settings, screen)
            t.rect.x = random.randint(0, settings.screen_width - t.rect.width)
            targets.add(t)

        # Collision: if a bullet hits a target
        collisions = pygame.sprite.groupcollide(
            bullets, targets, True, True
        )   # برخورد گلوله با دشمن هر دو حذف می شوند

        # If any target reaches bottom: GAME OVER!
        for t in targets.sprites():
            if t.rect.bottom >= settings.screen_height:
                print("GAME OVER!")
                sys.exit()

        # ---- Drawing ----
        screen.fill(settings.bg_color)
        ship.blitme()

        for b in bullets:
            b.draw_bullet()

        for t in targets:
            t.draw_target()

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    run_game()
