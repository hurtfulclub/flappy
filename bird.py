import pygame

from pygame.sprite import Sprite

import settings

class Bird(Sprite):
    
    def __init__(self, game_inst):
        super().__init__()
        self.gamesettings = settings.Settings() 
        self.screen = game_inst.screen
        self.color = self.gamesettings.birdcolor
        self.size = self.gamesettings.birdsize
        self.initx = self.gamesettings.width//5
        self.inity = self.gamesettings.height//2
        self.gravity = self.gamesettings.gravity
        self.speed = self.gamesettings.speed
        self.max_speed = self.gamesettings.max_speed
        self.jump_speed = self.gamesettings.jump_speed

        self.bird = pygame.rect.Rect(self.initx, self.inity, self.size, self.size)
        self.rect = self.bird
    
    # func to draw bird to screen

    def draw_bird(self):
        pygame.draw.rect(self.screen, self.color, self.bird)

    # updates bird position based on speed and gravity. 
    # sets bird position to ground if bird is going to 
    # hit ground on next tic

    def update_bird(self):
        if self.speed < self.max_speed:
            self.speed += self.gravity
        
        if self.bird.y + self.size + self.speed < self.gamesettings.height - self.gamesettings.ground_height:
            self.bird.y += self.speed
        else:
            self.bird.y = self.gamesettings.height - self.gamesettings.ground_height - self.size

    # func to make bird jump based on self.jump_speed    

    def jump_bird(self):
        self.speed = self.jump_speed
