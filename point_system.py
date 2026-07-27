import pygame
from asteroid import Asteroid
from constants import ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS


class Point_System:
    def __init__(self):
        self.point = 0
        self.font = pygame.font.Font(None, 36)

    def point_cal(self, asteroid: Asteroid):
        if asteroid.radius >= ASTEROID_MAX_RADIUS:
            self.point += 1
        elif asteroid.radius <= ASTEROID_MIN_RADIUS:
            self.point += 3
        else:
            self.point += 2

    def draw(self, screen):
        point_surface = self.font.render(f"Score:{self.point}", True, (255, 255, 255))

        screen.blit(point_surface, (10, 10))
