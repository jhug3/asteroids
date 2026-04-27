# Shot class - child of CircleShape

import pygame
from constants import SHOT_RADIUS
from constants import PLAYER_SHOOT_SPEED
from constants import LINE_WIDTH
from circleshape import CircleShape


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "yellow", self.position, SHOT_RADIUS, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt