from circleshape import CircleShape
import pygame

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> object:
        return pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)

    