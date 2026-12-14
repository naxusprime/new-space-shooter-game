import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
running=True
rect=pygame.Rect(12.5,12.5,50,50)
screen.fill("white")
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running = False
    pygame.draw.rect(screen,"aqua",rect)
    pygame.display.update()
