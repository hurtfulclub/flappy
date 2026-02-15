import pygame

class Settings():

    def __init__(self):
        self.height = 640
        self.width = 360
        self.screen_size = ((self.width, self.height))
        self.background_img = "placeholder"
        self.gravity = 1.1
        self.speed = 3
        self.max_speed = 20
        self.jump_speed = -15
        self.max_pipes = 5
        self.pipe_gap = -1 * self.height//3
        self.pipewidth = self.width//5
        self.pipeheight = self.height
        self.birdsize = self.width//10
        self.ground_height = self.height // 5

        
        self.birdcolor = pygame.Color(150, 20, 20)
        self.pipe_color = pygame.Color(50, 150, 50)
        self.ground_color = pygame.Color(80, 128, 77)

        