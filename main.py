import sys
from player import Player
from asteroid import Asteroid
from point_system import Point_System
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroidfield import AsteroidField
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    points = Point_System()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    clock = pygame.time.Clock()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField()
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    # UI variables for Game Over screen
    game_over_font = pygame.font.Font(None, 74)
    ui_font = pygame.font.Font(None, 50)
    button_width, button_height = 250, 60
    button_rect = pygame.Rect(
        (SCREEN_WIDTH - button_width) // 2,
        (SCREEN_HEIGHT // 2) + 50,
        button_width,
        button_height
    )
    game_over = False

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.MOUSEBUTTONDOWN and game_over:
                if button_rect.collidepoint(event.pos):
                    # Reset game state
                    updatable.empty()
                    drawable.empty()
                    asteroids.empty()
                    shots.empty()
                    points = Point_System()
                    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
                    AsteroidField()
                    game_over = False

        screen.fill("BLACK")

        if not game_over:
            updatable.update(dt)
            for asteroid in asteroids:
                if player.collides_with(asteroid) == True:
                    log_event("player_hit")
                    game_over = True
                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        points.point_cal(asteroid)
                        asteroid.split()
                        shot.kill()

        for sprite in drawable:
            sprite.draw(screen)
        points.draw(screen)

        if game_over:
            # Overlay semi-transparent background
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))

            # Game Over text
            game_over_surf = game_over_font.render("GAME OVER", True, "RED")
            game_over_rect = game_over_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            screen.blit(game_over_surf, game_over_rect)

            # Score text
            score_surf = ui_font.render(f"Final Score: {points.point}", True, "WHITE")
            score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
            screen.blit(score_surf, score_rect)

            # Play Again button
            pygame.draw.rect(screen, "WHITE", button_rect, border_radius=10)
            btn_surf = ui_font.render("Play Again", True, "BLACK")
            btn_rect = btn_surf.get_rect(center=button_rect.center)
            screen.blit(btn_surf, btn_rect)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
