import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, delta):
        self.position += self.velocity * delta

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            new_rotation = random.uniform(20, 50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_velocity = self.velocity * 1.2
            asteroid1 = Asteroid(
                self.position.x, self.position.y, new_radius)
            asteroid1.velocity = new_velocity
            asteroid1.velocity = asteroid1.velocity.rotate(+new_rotation)
            asteroid2 = Asteroid(
                self.position.x, self.position.y, new_radius)
            asteroid2.velocity = new_velocity
            asteroid1.velocity = asteroid2.velocity.rotate(-new_rotation)
