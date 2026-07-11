from circleshape import CircleShape
from constants import *
import pygame
class Shot(CircleShape) :
    def __init__(self, x, y) :
        super().__init__(x, y, SHOT_RADIUS)
        self.hitbox_radius = self.radius

    def draw(self, surface) :
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) :
        self.position +=  self.velocity * dt