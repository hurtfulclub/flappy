import pygame
from pygame.sprite import Sprite

import settings

#class to create pipes that populate the game
class Pipe(Sprite):
    
    def __init__(self, game_inst, offsety, offsetx):
        super().__init__()
        self.gamesettings = settings.Settings()
        self.screen = game_inst.screen
        self.color = self.gamesettings.pipe_color
        self.gap = self.gamesettings.pipe_gap 
        self.pipeheight = self.gamesettings.pipeheight
        self.pipewidth = self.gamesettings.pipewidth
        self.bot_pipe_init_pos = (self.pipeheight - self.gap) // 2
        self.top_pipe_init_pos = -1 * self.bot_pipe_init_pos

        self.pipebottom = pygame.Rect(0,self.bot_pipe_init_pos,self.pipewidth,self.pipeheight)
        self.pipetop = pygame.Rect(0, self.top_pipe_init_pos, self.pipewidth, self.pipeheight)

        self.pipebottom.y += offsety
        self.pipetop.y += offsety

        self.pipebottom.x += offsetx
        self.pipetop.x += offsetx

        self.rect = self.pipetop
    
    def draw_pipe(self):
        pygame.draw.rect(self.screen, self.color, self.pipebottom)
        pygame.draw.rect(self.screen, self.color, self.pipetop)

    def update_pipe(self):
        self.pipebottom.x -= self.gamesettings.speed
        self.pipetop.x -= self.gamesettings.speed
    
    def getx(self):
        return self.pipebottom.x

    def get_top_pipe(self):
        self.rect = self.pipetop
        return self

    def get_bottom_pipe(self):
        self.rect = self.pipebottom
        return self

    