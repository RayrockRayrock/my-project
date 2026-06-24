import constants
import circleshape
import pygame
class Shot(circleshape.CircleShape):
    def __init__(self, x, y):

        super().__init__(x, y, constants.SHOT_RADIUS)





    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, constants.LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt
