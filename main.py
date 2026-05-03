import pygame, constants
from character import Character
from weapon import Fireball
from health import HealthBar
pygame.init()
import time
import random

screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
pygame.display.set_caption("Dungeon Crawler")
# create clock for maintaining frame rate
clock = pygame.time.Clock()

# define player movement variables
moving_left = False
moving_right = False

# function to scale image
def scale_image (image, scale):
    w = image.get_width()
    h = image.get_height()
    return pygame.transform.scale(image, (w* scale, h*scale))

characters = ["amber_mcrosie", "evil_bobness"]
character_list = []
for character in characters:
    animation_types = ["idle","walk","run", "jump", "combat", "spell", "jump_straight", "hurt"]
    # load images
    animation_dict = {}
    for animation in animation_types:
        # reset temp list of images
        temp_list = []
        for i in range(15):
            try:
                img = pygame.image.load(f"assets/images/characters/{character}/{animation}/{i}.PNG").convert_alpha()
                img = scale_image(img, constants.SCALE)
                temp_list.append(img)
            except FileNotFoundError:
                break 
        animation_dict[f"{animation}"] = temp_list # making an animation dictionary

    character_list.append(animation_dict)

background_img = pygame.image.load(f"assets/images/background/field_background.jpg").convert_alpha()
background_img = pygame.transform.scale(background_img, (800, 600))

fireball_img = pygame.image.load("assets/images/weapons/fireball.png")

shot = False # no fireball shot yet
        
# create_player
amber = Character(100,520, character_list[0], screen)
bobness = Character(700, 520, character_list[1], screen)

#create health bars
amber_health = HealthBar(50, 300, amber.health)
bobness_health = HealthBar(750, 300, bobness.health)

# main game loop
running = True
#fireball = Fireball(fireball_img, 200, 200, screen, bobness)

while running:
    clock.tick(constants.FPS)
    screen.blit(background_img, (0,0))
    # calc player movment
    dx = 0
    if moving_right:
        dx = constants.SPEED
    if moving_left:
        dx = -constants.SPEED
        
    amber.move(dx, 0)

    
    #update player
    amber.update()
    bobness.check_closeness(amber) # if they are close to each other
    
    dead = bobness.update() # chekcing if health is 0 and bobness is done with dead animation
    if dead:
        running = False # ending the program

    # updating health bars
    amber_health.update(amber.health)
    bobness_health.update(bobness.health)

    # checking if dead
    health = bobness.health
    if health == 0:
        bobness.is_dead()

    amber.shoot_fireball(target=bobness, direction="right") # always checkig if amber shoots
    bobness.attack_amber(target=amber)
    
    # draw character
    amber.draw()
    bobness.draw()

    # drawing helath bars
    amber_health.draw(screen)
    bobness_health.draw(screen)

    


        
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        #take keyboard presses
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                moving_left = True
            if event.key == pygame.K_d:
                moving_right = True
            if event.key == pygame.K_SPACE:
                amber.jump()
            if event.key == pygame.K_j:
                bobness.jump()
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                moving_left = False
            if event.key == pygame.K_d:
                moving_right = False

        if pygame.mouse.get_pressed()[0]:
            shot = amber.send_spell()
            print(shot)


            
            
    pygame.display.update()

time.sleep(1) # so the user can register the death
pygame.quit()


