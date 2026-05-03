import pygame
import constants
class HealthBar():
    def __init__(self, x, y, health):
        self.x = x
        self.y = y
        self.health_count = health
        self.health = pygame.Rect(x,y,20,self.health_count)
        self.border = pygame.Rect(x,y,20,100)
    def update(self, health):
        self.health_count = health
        offset = 100 - self.health_count
        self.health = pygame.Rect(self.x, self.y + offset, 20, self.health_count)

    def draw(self, surface):
        pygame.draw.rect(surface, constants.RED, self.border, 1)
        pygame.draw.rect(surface, constants.RED, self.health)
        
