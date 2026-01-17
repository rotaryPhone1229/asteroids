import pygame
import circleshape
from constants import *
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
        self.radius = radius
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            new_vect1 = pygame.math.Vector2.rotate(self.velocity, rand_angle)
            new_vect2 = pygame.math.Vector2.rotate(self.velocity, -1 * rand_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            ass1 = Asteroid(self.position.x, self.position.y, new_radius)
            ass2 = Asteroid(self.position.x, self.position.y, new_radius)
            ass1.velocity = new_vect1 * 1.2
            ass2.velocity = new_vect2 * 1.2




