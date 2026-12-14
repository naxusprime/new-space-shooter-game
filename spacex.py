# importing the library
'''  import pygame

# initializing all the imported
# pygame modules
(numpass,numfail) = pygame.init()

# printing the number of modules 
# initialized successfully
print('Number of modules initialized successfully:',
      numpass)   # this is to verify weather it is working or not'''

import pygame
pygame.init()
screen=pygame.display.set_mode((800,700),pygame.RESIZABLE)
cap=pygame.display.set_caption("spacex")
last_size=screen.get_size()
# setting an icon
icon = pygame.image.load("icon.png").convert()
icon_r=pygame.transform.smoothscale(icon,last_size)
pygame.display.set_icon(icon)
color="red"
running=True
rectangle=pygame.Surface((30,40))
rectangle.fill("aqua")
sprite_raw=pygame.image.load("sprite.png").convert_alpha()
sprite=pygame.transform.smoothscale(sprite_raw,(200,340))

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        current_size=screen.get_size()
        if current_size != last_size:
                last_size=current_size
                icon_r=pygame.transform.smoothscale(icon,last_size)

    screen.fill(color)
    screen.blit(icon_r,(0,0))
    screen.blit(sprite,(300,50))
    pygame.display.flip()
   
pygame.quit()