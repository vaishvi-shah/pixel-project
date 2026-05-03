import pygame
import constants
import math
from weapon import Fireball
import random


class Character():
    def __init__(self, x, y, animation_dict, surface):
        self.flip = False
        self.og_x = x
        self.og_y = y
        self.dx = 0
        self.dy = 0

        self.frame_index = 0
        self.action = "idle" 
        self.animation_dict = animation_dict
        self.running = False
        self.image = animation_dict[self.action][self.frame_index]
        self.update_time = pygame.time.get_ticks()
        self.rect = pygame.Rect(0,0,self.image.get_width(),self.image.get_height())
        self.rect.center = (x,y)
        self.jumping = False
        self.combat_mode = False
        self.spell_time = pygame.time.get_ticks()
        self.spell = False
        self.health = 100
        fireball = False
        self.spell_shot = 1500
        self.fireball_x = self.rect.x
        self.fireball_y = self.rect.y
        self.surface = surface
        self.fireball_img = pygame.image.load("assets/images/weapons/fireball.png")
        self.fireball = Fireball(self.fireball_img, self.fireball_x, self.fireball_y, self.surface, self)
        self.dead = False
        self.do_fireball = False
        self.last_jumped = pygame.time.get_ticks()
        self.send_attack = False # spell for evil character
        self.last_attacked = pygame.time.get_ticks()
        self.attack_cooldown = 3000
        
    def move(self, dx, dy):
        if self.jumping == False:
            self.running = False
            if dx < 0:
                self.flip = True
            if dx != 0:
                self.running = True
            if dx > 0:
                self.flip = False
            if not self.jumping:
                self.rect.x += dx
                self.rect.y += dy


    def update(self):
        # check what action the player is performing
        if self.running == True:
            self.update_action("walk")
        elif self.dead == True:
            self.update_action("hurt")
        elif self.jumping == True:
            if self.combat_mode == True:
                self.update_action("jump")
            else:
                self.update_action("jump_straight")
        elif self.spell == True:
            self.update_action("spell")
        elif self.combat_mode == True:
            self.update_action("combat")

        else:
            self.update_action("idle")

        animation_cooldown = 70
        # handle animation
        # update image
        self.image = self.animation_dict[self.action][self.frame_index]
        # check if enough time has passed since last update
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
        if self.action == "hurt" and self.frame_index >= len(self.animation_dict[self.action]):
            return True
            
            # Jumping animation
        if self.jumping == True:
            if 2 < self.frame_index < 6:
                self.rect.y-= 5
            if 6 < self.frame_index < 10:
                self.rect.y += 5
    
        # check if the animation has finished
        if self.frame_index >= len(self.animation_dict[self.action]):
            # only jumping once, sending spell once, etc
            if self.action == "jump" or self.action == "jump_straight":
                self.jumping = False
            if self.action == "spell":
                self.spell = False
            self.frame_index = 0
        # repositioning if it is glitchy
        if not self.jumping and self.rect.center != (self.rect.centerx, self.og_y):
            print(self.rect.center)
            print(self.rect.x, self.og_y)
            self.rect.center = (self.rect.x, self.og_y)

    def update_action(self, new_action):
        # check if the new action different to the previous one
        if new_action != self.action:
             self.action = new_action
             self.frame_index = 0
             self.update_time = pygame.time.get_ticks()


    def jump(self):
        self.jumping = True
        

    def check_closeness(self, player):
        if abs(player.rect.x - self.rect.x) < 500:
            self.flip = True
            self.combat_mode = True
            player.combat_mode = True
            if pygame.time.get_ticks() - self.last_attacked >= self.attack_cooldown:
                self.send_attack = True
                self.fireball.return_home()
                self.last_attacked = pygame.time.get_ticks()

        else:
            self.flip = False
            self.combat_mode = False
            player.combat_mode = False
            self.send_attack = False
            # only being in combat mode if the two players are close to each other

            
    def send_spell(self):
        spell_cooldown = 1000
        if self.combat_mode == True: # can only fire in combat mode
            if pygame.time.get_ticks() - self.spell_shot >= spell_cooldown and not self.do_fireball: # only letting player shoot once every second
                self.spell = True
                self.spell_shot = pygame.time.get_ticks()
                self.fireball.return_home()
                self.do_fireball = True # resetting cooldown
                return True # returning true so bobness knows to jump

    def attack_amber(self, target):
        if self.send_attack == True:
            print("before draw")
            self.fireball.draw(self.surface,"evil")
            print("after draw")
            touching = self.fireball.check_touching(target)
            print(not touching and self.fireball.rect.x > 20)
            if not touching and self.fireball.rect.x > 20:
                self.fireball.rect.x -= constants.fireball_speed
            else:
                self.send_attack = False
            


    def shoot_fireball(self, target, direction):
            
        if self.do_fireball == True:
            #self.fireball.center =(self.rect.centerx, self.rect.centery)
            touching = self.fireball.check_touching(target)
            if not touching and self.fireball.rect.x < constants.SCREEN_WIDTH - 20 or not touching and self.fireball.rect.x >= 10 and abs(target.rect.x - self.fireball.rect.x) < 100:
                #not drawing if not fired or hit target or dodged by target

                self.fireball.draw(self.surface,"amber")
                if direction == "right":
                    self.fireball.rect.x += constants.fireball_speed # moivng otwards bobness if right
                    if abs(self.fireball.rect.x - target.rect.x) <= 250:

                    # if it is close
                        target.should_jump() # let bobness jump maybe

                else:
                    self.fireball.rect.x -= constants.fireball_speed # moving towards amber if left

            else:
                self.do_fireball = False # does not fire the fireball again


    def is_dead(self):
        self.dead = True # triggers hurt


    def should_jump(self):
        if pygame.time.get_ticks() - self.last_jumped >= 1000: 
            choices = ["yes", "no"]
            choice = random.choice(choices)
            print(choice)
            if choice == "yes":
                self.jumping = True
            self.last_jumped = pygame.time.get_ticks()


                    
    def draw(self):
        flipped_image = pygame.transform.flip(self.image, self.flip, False)
        self.surface.blit(flipped_image, self.rect)
        pygame.draw.rect(self.surface,constants.RED,self.rect, -1)


