import pygame
pygame.init()
screen = pygame.display.set_mode((600,400),pygame.RESIZABLE)
running = True
while running:
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running = False
    screen.fill((0,0,0))
    pygame.draw.rect(screen,(255,255,0),(50,10,100,200),3)
    pygame.draw.circle(screen,(0,0,255),(100,200),80,10)
    pygame.draw.line(screen,(255,0,0),(0,0),(300,200),80)
    pygame.display.update()
pygame.quit()