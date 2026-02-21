import pygame

import settings

class Dialog():
    def __init__(self, game_inst):
        self.gamesettings = settings.Settings()
        self.screenwidth = self.gamesettings.width
        self.screenheight = self.gamesettings.height
        self.screen = game_inst.screen
        self.size = self.gamesettings.buttonsize
        self.startbutton_img = pygame.image.load('./assets/FB_Start.png').convert_alpha()
        self.exitbutton_img = pygame.image.load('./assets/FB_Exit.png').convert_alpha()
        self.start_rect = self.startbutton_img.get_rect()
        self.exit_rect = self.exitbutton_img.get_rect()
        self.scale_buttons()
        self.cur_exit_rect = self.startbutton_img.get_rect()
        self.cur_start_rect = self.exitbutton_img.get_rect()


    
    def scale_buttons(self):
        self.start_rect.center = ((self.screenwidth//2, self.screenheight//1.5))
        scalefactor = self.size / self.startbutton_img.get_rect().width
        self.startbutton_img = pygame.transform.scale_by(self.startbutton_img, scalefactor)
        self.exitbutton_img = pygame.transform.scale_by(self.exitbutton_img, scalefactor)
        

    def draw_intro_screen(self):
        buttonsurface = pygame.Surface((self.screenwidth // 1.4, self.start_rect.height), pygame.SRCALPHA)
        local_start_rect = self.startbutton_img.get_rect()
        buttonsurfacerect = buttonsurface.get_rect()
        buttonsurfacerect.center = ((self.screenwidth//2, self.screenheight//1.3))
        local_start_rect.center = ((buttonsurfacerect.width//2,0))
        local_start_rect.top = 0
        self.cur_start_rect.topleft = ((local_start_rect.x + buttonsurfacerect.x, local_start_rect.y + buttonsurfacerect.y))
        buttonsurface.blit(self.startbutton_img, local_start_rect)
        self.screen.blit(buttonsurface,buttonsurfacerect)


    def draw_outro_screen(self):
        buttonsurface = pygame.Surface((self.screenwidth // 1.4, self.start_rect.height), pygame.SRCALPHA)
        local_start_rect = self.startbutton_img.get_rect()
        local_exit_rect = self.exitbutton_img.get_rect()
        buttonsurfacerect = buttonsurface.get_rect()
        buttonsurfacerect.center = ((self.screenwidth//2, self.screenheight//1.3))
        local_start_rect.topleft = ((0,0))
        local_exit_rect.topright = ((buttonsurfacerect.width, 0))
        self.cur_start_rect = local_start_rect
        self.cur_exit_rect = local_exit_rect
        buttonsurface.blit(self.startbutton_img, local_start_rect)
        buttonsurface.blit(self.exitbutton_img, local_exit_rect)
        self.cur_start_rect.topleft = ((local_start_rect.x + buttonsurfacerect.x, local_start_rect.y + buttonsurfacerect.y))
        self.cur_exit_rect.topleft = ((local_exit_rect.x + buttonsurfacerect.x, local_exit_rect.y + buttonsurfacerect.y))
        self.screen.blit(buttonsurface,buttonsurfacerect)

    def get_start(self):
        return self.cur_start_rect