import sys
import pygame
import player
import asteroid
import asteroidfield
import shot
from logger import log_state, log_event 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt : float = 0.0

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    player1 = player.Player( SCREEN_WIDTH /2, SCREEN_HEIGHT/2)
    asteroids = pygame.sprite.Group()
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers= updatable
    ast_obj = asteroidfield.AsteroidField()
    shot.Shot.containers = (shots, drawable, updatable)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)
        for ast in asteroids:
            for sh in shots:
                if sh.collides_with(ast):

                    log_event("asteroid_shot")
                    sh.kill()
                    ast.split()
                if ast.collides_with(player1):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
        for obj in drawable:
            obj.draw(screen)


        pygame.display.flip()
        dt = clock.tick(60) /1000

if __name__ == "__main__":
    main()
