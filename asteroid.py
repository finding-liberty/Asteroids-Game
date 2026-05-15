import circleshape
import constants
import pygame
from logger import log_event
import random




class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_dir = self.velocity.rotate(angle)
            inv_dir = self.velocity.rotate(-(angle))
            new_rad = self.radius - constants.ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_rad)
            new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_rad)
            new_asteroid_1.velocity = new_dir * 1.2
            new_asteroid_2.velocity = inv_dir * 1.2