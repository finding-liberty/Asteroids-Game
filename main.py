import pygame
import constants
from logger import log_state
import player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    main_char = player.Player((constants.SCREEN_WIDTH / 2), (constants.SCREEN_HEIGHT / 2), constants.PLAYER_RADIUS)
    while True:
        log_state()
        clock.tick(120)
        dt = (clock.tick(120) / 100)
        for event in pygame.event.get():
            main_char.update(dt)
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        main_char.draw(screen)
        pygame.display.flip()
        





if __name__ == "__main__":
    main()
