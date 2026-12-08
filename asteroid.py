from constants import ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> object:
        return pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_dir = random.uniform(20, 50)
        new_speed_1 = self.velocity.rotate(new_dir)
        new_speed_2 = self.velocity.rotate(-new_dir)
        self.radius = self.radius - ASTEROID_MIN_RADIUS
        Asteroid(self.position.x, self.position.y, self.radius).velocity = new_speed_1 * 1.2
        Asteroid(self.position.x, self.position.y, self.radius).velocity = new_speed_2 * 1.2