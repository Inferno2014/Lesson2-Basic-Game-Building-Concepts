import pygame
pygame.init()
screen = pygame.display.set_mode((600,400),pygame.RESIZABLE)
running = True
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running = False
    screen.fill((255,0,0))
    pygame.draw.rect(screen,(0,255,0),(50,10,100,200))
    pygame.display.update()
    clock.tick(30)
pygame.quit()