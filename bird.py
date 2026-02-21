import pygame

from pygame.sprite import Sprite

import settings

class Bird(Sprite):
    
    def __init__(self, game_inst):
        super().__init__()
        self.gamesettings = settings.Settings() 
        self.screen = game_inst.screen
        self.original_img = pygame.image.load('./assets/FB_Bird.png').convert_alpha()
        self.bird_img = pygame.image.load('./assets/FB_Bird.png').convert_alpha()
        self.color = self.gamesettings.birdcolor
        self.size = self.gamesettings.birdsize
        self.initx = self.gamesettings.width//5
        self.inity = self.gamesettings.height//2
        self.gravity = self.gamesettings.gravity
        self.speed = self.gamesettings.speed
        self.max_speed = self.gamesettings.max_speed
        self.jump_speed = self.gamesettings.jump_speed
        self.speeddif = self.max_speed - self.jump_speed
        self.maxrot = -90
        self.minrot = 35
        self.rotdif = self.maxrot - self.minrot
        self.scalefactor = self.rotdif / self.max_speed
        self.angle = 0

        self.scale_bird()
        self.rect = self.original_img.get_rect()
        self.original_img.get_rect().x = self.initx
        self.original_img.get_rect().y = self.inity
        self.rect.x = self.initx
        self.rect.y = self.inity 
    
    # func to draw bird to screen

    def draw_bird(self, drawscreen):
        #pygame.draw.rect(drawscreen, (255, 0, 0), self.rect, self.rect.width)
        drawscreen.blit(self.bird_img,self.rect)

    # updates bird position based on speed and gravity. 
    # sets bird position to ground if bird is going to 
    # hit ground on next tic

    def update_bird(self):
        self.rotate_bird()
        if self.speed < self.max_speed:
            self.speed += self.gravity
        
        if self.rect.y + self.size + self.speed < self.gamesettings.height - self.gamesettings.ground_height:
            self.rect.y += self.speed
        else:
            self.rect.y = self.gamesettings.height - self.gamesettings.ground_height - self.size
        

    # func to make bird jump based on self.jump_speed    

    def jump_bird(self):
        self.speed = self.jump_speed
    
    def scale_bird(self):
        factor = self.size / self.bird_img.get_rect().height
        self.bird_img = pygame.transform.scale_by(self.bird_img, factor)
        self.original_img = pygame.transform.scale_by(self.original_img, factor)

    def rotate_bird(self):
        centerref = self.rect.center
        self.bird_img = pygame.transform.rotate(self.original_img, self.find_rotation())
        self.rect = pygame.transform.scale_by(self.original_img, 1).get_rect(center=self.rect.center)
        self.rect.center = centerref
    
    def find_rotation(self):
        scaled = self.speed * self.scalefactor
        if self.speed < 0:
            rotval = self.minrot
        else:
            rotval = self.minrot + scaled
        return rotval

    def reset_bird(self):
        self.bird_img = pygame.transform.rotate(self.original_img, 0)
        self.rect.x = self.initx
        self.rect.y = self.inity 

