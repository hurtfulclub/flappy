import pygame
from pygame.sprite import Sprite

import settings

#class to create pipes that populate the game
class Pipe(Sprite):
    
    def __init__(self, game_inst, offsety, offsetx):
        super().__init__()
        self.gamesettings = settings.Settings()
        self.screen = game_inst.screen
        self.pipebot_img = pygame.image.load('./assets/FB_PipeBottom.png').convert()
        self.pipetop_img = pygame.image.load('./assets/FB_PipeTop.png').convert()
        self.color = self.gamesettings.pipe_color
        self.collidercolor = pygame.Color(255, 170, 206, 0)
        self.gap = self.gamesettings.pipe_gap 
        self.pipeheight = self.gamesettings.pipeheight
        self.pipewidth = self.gamesettings.pipewidth
        self.xgap = self.pipewidth
        self.bot_pipe_init_pos = (self.pipeheight - self.gap) // 2
        self.top_pipe_init_pos = -1 * self.bot_pipe_init_pos

        self.scale_pipebot()
        self.scale_pipetop()

        self.pipebottom = self.pipebot_img.get_rect()
        self.pipetop = self.pipebot_img.get_rect()
        self.pipetopcap = self.pipetop_img.get_rect()
        self.pipebottomcap = self.pipetop_img.get_rect()

        self.pipebottom.x = self.xgap
        self.pipebottom.y = self.bot_pipe_init_pos
        self.pipetop.x = self.xgap
        self.pipetop.y = self.top_pipe_init_pos
        self.pipebottomcap.x = self.xgap
        self.pipebottomcap.y = self.bot_pipe_init_pos
        self.pipetopcap.x = self.xgap
        self.pipetopcap.y = self.top_pipe_init_pos
        self.pipebottomcollider = pygame.Rect(self.xgap,self.bot_pipe_init_pos,self.pipewidth,self.pipeheight)
        self.pipetopcollider = pygame.Rect(self.xgap, self.top_pipe_init_pos, self.pipewidth, self.pipeheight)
        self.pipecounter = pygame.Rect(self.pipewidth//2, 0, 10, self.gamesettings.height)

        self.pipebottom.y += offsety
        self.pipetop.y += offsety
        self.pipebottomcap.y += offsety
        self.pipetopcap.y += offsety + self.pipeheight - self.pipetopcap.height
        self.pipebottomcollider.y += offsety
        self.pipetopcollider.y += offsety

        self.pipebottom.x += offsetx
        self.pipetop.x += offsetx
        self.pipebottomcap.x += offsetx - (0.05 * self.pipebottomcollider.width)
        self.pipetopcap.x += offsetx - (0.05 * self.pipebottomcollider.width)
        self.pipebottomcollider.x += offsetx
        self.pipetopcollider.x += offsetx
        self.pipecounter.x += offsetx

        self.rect = self.pipetop
    
    def draw_pipe(self, drawscreen):
        drawscreen.blit(self.pipebot_img,self.pipebottom)
        drawscreen.blit(self.pipebot_img,self.pipetop)
        drawscreen.blit(self.pipetop_img,self.pipebottomcap)
        drawscreen.blit(self.pipetop_img,self.pipetopcap)
        #pygame.draw.rect(drawscreen, self.color, self.pipetopcollider)
        #pygame.draw.rect(drawscreen, self.color, self.pipebottomcollider)


    def update_pipe(self):
        self.pipebottom.x -= self.gamesettings.speed
        self.pipetop.x -= self.gamesettings.speed
        self.pipebottomcap.x -= self.gamesettings.speed
        self.pipetopcap.x -= self.gamesettings.speed
        self.pipebottomcollider.x -= self.gamesettings.speed
        self.pipetopcollider.x -= self.gamesettings.speed
        self.pipecounter.x -= self.gamesettings.speed
    
    def getx(self):
        return self.pipebottom.x

    def get_top_pipe(self):
        self.rect = self.pipetopcollider
        return self

    def get_bottom_pipe(self):
        self.rect = self.pipebottomcollider
        return self
    
    def get_counter(self):
        self.rect = self.pipecounter
        return self
    
    def remove_counter(self):
        self.pipecounter.x = 0
    
    def scale_pipebot(self):
        factorx = self.pipewidth / self.pipetop_img.get_rect().width
        self.pipetop_img = pygame.transform.scale_by(self.pipetop_img, factorx)
        factorx = self.pipewidth / self.pipebot_img.get_rect().width
        factorx *= .9
        factory = self.pipeheight / self.pipebot_img.get_rect().height
        self.pipebot_img = pygame.transform.scale_by(self.pipebot_img, (factorx, factory))

    def scale_pipetop(self):
        pass


    