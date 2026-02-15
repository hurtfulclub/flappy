import pygame
from random import randint

import settings, bird, pipe, ground


class Flappy():

    #initializing pygame with necessary components
    def __init__(self):
        pygame.init()
        self.gamesettings = settings.Settings()
        self.screenwidth = self.gamesettings.width
        self.screeneheight = self.gamesettings.height
        self.pipes = pygame.sprite.Group()
        self.max_pipes = self.gamesettings.max_pipes
        pygame.display.set_caption("Flappybird")
        self.screen = pygame.display.set_mode(self.gamesettings.screen_size)
        self.bird = bird.Bird(self)
        self.ground = ground.Ground(self)
        self.clock = pygame.time.Clock()
        self.game_active = False
        self.is_collided = False
        self.running = True

    #function to run game
    def run_game(self):

        self.spawn_pipe()
        
        while self.running:
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        self.running = False
                    if event.key == pygame.K_SPACE:
                        if not self.is_collided:
                            self.game_active = True
                            self.bird_jump()

            self.draw_screen()
            self.clock.tick(60)

        pygame.quit()


    def draw_screen(self):
        
        self.screen.fill((123, 203, 240))
        self.pipe_draw()
        self.pipe_update()
        self.ground_draw()
        self.bird_update()
        pygame.display.flip()

    def spawn_pipe(self):
        if len(self.pipes) > 0:
            prevx = list(self.pipes)[-1].getx()
            new_pipe = pipe.Pipe(self, randint(-self.screeneheight//4, self.screeneheight//10), prevx + self.screenwidth/1.5)
            self.pipes.add(new_pipe)
        
        else:
            new_pipe = pipe.Pipe(self, randint(-self.screeneheight//4,self.screeneheight//10), self.screenwidth)
            self.pipes.add(new_pipe)
        
        new_pipe.draw_pipe()

    def pipe_draw(self):
        if len(self.pipes) < self.max_pipes:
            self.spawn_pipe()
            

    def pipe_update(self):
        for pipe in self.pipes:
            if pipe.getx() + self.gamesettings.pipewidth < 0:
                self.pipes.remove(pipe)
                
            if self.game_active:
                pipe.update_pipe()
    
            pipe.draw_pipe()

    def bird_update(self):
        self.bird.draw_bird()
        if self.game_active and self.bird.rect.y + self.bird.size < (self.gamesettings.height - self.ground.ground_height):
            self.bird.update_bird()
            self.bird_collision()

        elif self.is_collided:
           if self.bird.rect.y + self.bird.size < (self.gamesettings.height - self.ground.ground_height):
                self.bird.update_bird()

    def bird_jump(self):
        self.bird.jump_bird()
    
    def ground_draw(self):
        self.ground.draw_ground()

    def bird_collision(self):
        for pipe in self.pipes:
            if (
                self.bird.rect.colliderect(pipe.get_top_pipe().rect)
                or self.bird.rect.colliderect(pipe.get_bottom_pipe().rect)
                or self.bird.rect.y + self.bird.size > (self.gamesettings.height - self.ground.ground_height)
            ):
                self.is_collided = True
                self.game_active = False
    
    def collided(self):
        if self.is_collided:
            self.game_active == False
        else:
            self.bird_jump()



if __name__ == "__main__":
    flappy = Flappy()
    flappy.run_game()
