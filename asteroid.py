import circleshape
import pygame
import constants


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, constants.LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt



