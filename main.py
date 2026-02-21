import pygame
from random import randint

import settings, bird, pipe, ground, counter, dialog


class Flappy():

    #initializing pygame with necessary components
    def __init__(self):
        pygame.init()
        self.background_img = pygame.image.load('./assets/FB_BG.jpg')
        self.bg_rect = self.background_img.get_rect()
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
        self.intro_screen = True
        self.outro_screen = False
        self.game_active = False
        self.is_collided = False
        self.counter = counter.Counter(self)
        self.dialog_run = dialog.Dialog(self)
        self.running = True

    #function to run game & button presses
    def run_game(self):

        self.scale_img()
        self.spawn_pipe()
        
        while self.running:
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        self.running = False
                    if event.key == pygame.K_SPACE:
                        if not self.is_collided and not self.intro_screen:
                            self.game_active = True
                            self.bird_jump()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if self.dialog_run.get_start().collidepoint(pos):
                        if self.intro_screen:
                            self.intro_screen = False
                        elif self.outro_screen:
                            self.bird.reset_bird()
                            self.counter.reset_score()
                            self.outro_screen = False
                            self.is_collided = False
                            self.reset_pipes()

            self.draw_screen()
            self.clock.tick(60)

        pygame.quit()

    #function to draw and update screen
    def draw_screen(self):
        
        self.screen.blit(self.background_img,(0,0))
        self.pipe_draw()
        self.pipe_update()
        self.ground_draw()
        if self.intro_screen:
            self.dialog_run.draw_intro_screen()
        elif self.outro_screen:
            self.print_score()
            self.bird_update()
            self.dialog_run.draw_outro_screen()
        else:
            self.bird_update()
            self.print_score()
        pygame.display.flip()

    #creates pipes
    def spawn_pipe(self):
        if len(self.pipes) > 0:
            prevx = list(self.pipes)[-1].getx()
            new_pipe = pipe.Pipe(self, randint(-self.screeneheight//4, self.screeneheight//15), prevx + self.screenwidth/1.5)
            self.pipes.add(new_pipe)
        
        else:
            new_pipe = pipe.Pipe(self, randint(-self.screeneheight//4,self.screeneheight//15), self.screenwidth)
            self.pipes.add(new_pipe)
        
        new_pipe.draw_pipe(self.screen)
    
    #func to spawn new pipes
    def pipe_draw(self):
        if len(self.pipes) < self.max_pipes:
            self.spawn_pipe()
            
    #func to updates pipe location and remove old pipes
    def pipe_update(self):
        for pipe in self.pipes:
            if pipe.getx() + self.gamesettings.pipewidth < 0:
                self.pipes.remove(pipe)
                
            if self.game_active:
                pipe.update_pipe()
    
            pipe.draw_pipe(self.screen)

    #func to update birds pos and check collision
    def bird_update(self):
        self.bird.draw_bird(self.screen)
        if self.game_active and self.bird.rect.y + self.bird.size <= (self.gamesettings.height - self.ground.ground_height):
            self.bird.update_bird()
            self.bird_collision()

        elif self.is_collided:
           if self.bird.rect.y + self.bird.size < (self.gamesettings.height - self.ground.ground_height):
                self.bird.update_bird()

    #func to make bird jump
    def bird_jump(self):
        self.bird.jump_bird()

   #func for ground 
    def ground_draw(self):
        self.ground.draw_ground(self.screen)

    #func to check bird collision w ground/top pipe/bot pipe
    def bird_collision(self):
        for pipe in self.pipes:
            if self.bird.rect.colliderect(pipe.get_counter().rect):
                pipe.remove_counter()
                self.counter.increase_score()
                print(self.counter.score)
            if (
                self.bird.rect.colliderect(pipe.get_top_pipe().rect)
                or self.bird.rect.colliderect(pipe.get_bottom_pipe().rect)
                or self.bird.rect.y + self.bird.size >= (self.gamesettings.height - self.ground.ground_height)
            ):
                print("collided")
                self.is_collided = True
                self.game_active = False
                self.outro_screen = True


    def scale_img(self):
        if self.screeneheight >= self.screenwidth:
            factor = (self.screeneheight - self.ground.ground_height) / self.background_img.get_rect().height
            self.background_img = pygame.transform.scale_by(self.background_img, factor)

    def print_score(self):
        self.counter.draw_score(self.screen)
    
    def reset_pipes(self):
        for pipe in self.pipes:
            self.pipes.remove(pipe)

if __name__ == "__main__":
    flappy = Flappy()
    flappy.run_game()
