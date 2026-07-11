from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random
import math
class Asteroid(CircleShape) :
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius
        self.hitbox_radius = self.radius

    def draw(self, surface) :
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) :
        self.position +=  self.velocity * dt

    def split(self) :
        self.kill()
        log_event("asteroid_split")
        if self.radius <= ASTEROID_MIN_RADIUS :
            return
        vel1 = self.velocity.rotate(random.uniform(20, 50))
        vel2 = self.velocity.rotate(-1 * random.uniform(20, 50))
        rad = self.radius - ASTEROID_MIN_RADIUS
        dir = []
        dir.append(random.uniform(0,1)*2-1) #-1 or 1
        dir.append(random.uniform(0,1)*2-1) #-1 or 1
        dir.append(-1 * dir[0])  #always the opposite of dir[0]
        dir.append(-1 * dir[1])  #always the opposite of dir[1]  
        asteroid1 = Asteroid(self.position[0]+rad*1.1*dir[0], 
                             self.position[1]+rad*1.1*dir[1], rad)
        asteroid1.velocity = vel1 * ASTEROID_SPLIT_SPEED_MULTIPLIER
        asteroid2 = Asteroid(self.position[0]+rad*1.1*dir[2], 
                             self.position[1]+rad*1.1*dir[3], rad)
        asteroid2.velocity = vel2 * ASTEROID_SPLIT_SPEED_MULTIPLIER
    
    def bounce(self, other) :
        log_event("asteroids_bounced")
        center = (self.position + other.position) / 2
        dir_self = (self.position - center).normalize()
        dir_other = (other.position - center).normalize()
        while self.collides_with(other) :
            self.position += dir_self
            other.position += dir_other
        self.velocity = self.velocity.rotate(random.uniform(20, 50))
        other.velocity = other.velocity.rotate(-1 * random.uniform(20, 50))


        

            