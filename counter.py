import pygame

import settings

class Counter():
    def __init__(self, game_inst):
        self.gamesettings = settings.Settings()
        self.screen = game_inst.screen
        self.score = 0
        self.color = pygame.Color(255,255,255,255)
        self.shadow = pygame.Color(0,0,0,255)
        self.score_display_font = pygame.font.Font('./assets/8bit.ttf', 80)

    def draw_score(self, drawscreen):
        self.score_text = self.score_display_font.render(str(self.score), True, self.color)
        self.score_text_shadow = self.score_display_font.render(str(self.score), True, self.shadow)
        textbox = self.score_text.get_rect()
        textbox_shadow = self.score_text_shadow.get_rect()
        textbox.center = (self.gamesettings.width // 2, self.gamesettings.height // 7)
        textbox_shadow.center = (textbox.centerx + textbox.width//10, textbox.centery + textbox.width//7)
        drawscreen.blit(self.score_text_shadow,textbox_shadow)
        drawscreen.blit(self.score_text,textbox)
    
    def increase_score(self):
        self.score += 1
    
    def reset_score(self):
        self.score = 0
        



