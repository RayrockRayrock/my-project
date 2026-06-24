import circleshape
import random
import pygame
import constants
import logger


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, constants.LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return 
        logger.log_event("asteroid_split")
        angle = random.uniform(20, 50)
        first_ast = self.velocity.rotate(angle)
        second_ast = self.velocity.rotate(-angle)
        smal_ast_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x , self.position.y, smal_ast_radius)
        ast2 = Asteroid(self.position.x , self.position.y, smal_ast_radius)

        ast1.velocity = first_ast * 1.2
        ast2.velocity = second_ast *1.2




