import pygame

pygame.init()
pygame.display.set_caption("Flappybird")
screen = pygame.display.set_mode((360,640))
clock = pygame.time.Clock()
running = True

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
    
    screen.fill((123, 203, 240))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()