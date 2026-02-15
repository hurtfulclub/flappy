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
        
        self.ground = pygame.rect.Rect(0, self.height - self.ground_height, self.width, self.ground_height)

    def draw_ground(self):
        pygame.draw.rect(self.screen, self.color, self.ground)