import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
running=True
rect=pygame.Rect(12.5,12.5,50,50)
screen.fill("white")
space=pygame.image.load("main_player.png").convert_alpha()
space_scale=pygame.transform.smoothscale(space,screen.get_size())
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running = False
    #pygame.draw.rect(screen,"aqua",rect)
    screen.blit(space_scale,(0,0))
    pygame.display.update()
