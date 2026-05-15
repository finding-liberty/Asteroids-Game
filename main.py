import pygame
import constants
from logger import log_state, log_event
import player
import asteroid
from asteroidfield import AsteroidField 
import sys
import shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    shot.Shot.containers = (shots, drawable, updatable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    player.Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    danger_zone = AsteroidField()
    main_char = player.Player((constants.SCREEN_WIDTH / 2), (constants.SCREEN_HEIGHT / 2), constants.PLAYER_RADIUS)
    while True:
        log_state()
        clock.tick(60)
        dt = (clock.tick(60) / 100)
        for event in pygame.event.get():
            updatable.update(dt)
            for roid in asteroids:
                for bullet in shots:
                        if bullet.collides_with(roid):
                            log_event("asteroid_shot")
                            roid.split()
                            bullet.kill()
            for roid in asteroids:
                if roid.collides_with(main_char):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for drawables in drawable:
            drawables.draw(screen)
        pygame.display.flip()
        





if __name__ == "__main__":
    main()
