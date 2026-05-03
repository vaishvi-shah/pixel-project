import constants
import pygame
class Fireball():
    def __init__(self, image, x, y, surface, player):
        self.x = x
        self.y = y
        self.rect = pygame.Rect(self.x,self.y, 40, 40)
        self.image = image
        self.update_time = pygame.time.get_ticks()
        self.player = player
    def return_home(self):
        self.rect.center = (self.player.rect.x, self.player.rect.y + 75)
    def draw(self, surface, name):
        print(f"{name}'s fireball")
        surface.blit(self.image, self.rect)
        pygame.draw.rect(surface,constants.RED,self.rect, 1)
        
    def check_touching(self, target):
        if target.rect.x - self.rect.x < 5:
            if self.rect.y - target.rect.y <= 75: # if the target has NOT jumped
                print("Hit")
                target.health -= 10
            return True
        else:
            return False
