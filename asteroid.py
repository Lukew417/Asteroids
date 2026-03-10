from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
import pygame
from circleshape import CircleShape
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            old_radius = ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, old_radius)
            new_asteroid_2 = Asteroid(self.position.x, self.position.y, old_radius)
            new_asteroid_1.velocity = self.velocity.rotate(random.uniform(20,50))*1.2
            new_asteroid_2.velocity = self.velocity.rotate(random.uniform(-20,-50))*1.2
            
