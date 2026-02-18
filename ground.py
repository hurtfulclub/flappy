import pygame

import settings

class Ground():
    
    def __init__(self, game_inst):
        self.gamesettings = settings.Settings()
        self.screen = game_inst.screen
        self.width = self.gamesettings.width
        self.height = self.gamesettings.height
        self.ground_height = self.gamesettings.ground_height 
        self.color = self.gamesettings.ground_color
        self.ground_img = pygame.image.load('./assets/FB_Ground.png').convert()
        self.rect = self.ground_img.get_rect()
        self.scale_ground()
        self.rect.y = self.height - self.ground_height
        self.ground = pygame.rect.Rect(0, self.height - self.ground_height, self.width, self.ground_height)

    def draw_ground(self, drawscreen):
        drawscreen.blit(self.ground_img,self.rect)
        #pygame.draw.rect(self.screen, self.color, self.ground)

    def scale_ground(self):
        factorx = self.width / self.rect.width
        self.ground_img = pygame.transform.scale_by(self.ground_img, factorx)
        self.rect = self.ground_img.get_rect()

        if self.ground_height > self.rect.height:
            factory = self.ground_height / self.rect.height
            self.ground_img = pygame.transform.scale_by(self.ground_img, factory)