
import pygame
import math
import random

pygame.init()
surf=pygame.image.load("icon.png")
screen = pygame.display.set_mode((800, 600),pygame.RESIZABLE)
pygame.display.set_caption("space kahut")
pygame.display.set_icon(surf)

# Triangle position
x = 400
y = 300

# enemy position [x,y,dx,dy,last_direction_change,health,last_shot]
enemies=[[150,150,0,0,0,3,1500],[300,200,0,0,0,2,9999],[500,100,0,0,0,3,0],[200,450,0,0,0,3,300]]
es=25


# Movement speed
speed = 5
enemy_speed=3
player_health=10

running = True
clock=pygame.time.Clock()

# rotating function
def rotation(x,y,angle):
    new_x=x*math.cos(angle)-y*math.sin(angle)
    new_y=x*math.sin(angle)+y*math.cos(angle)
    return new_x,new_y

# centoid 
def triangle_centroid(p1, p2, p3):
    cx = (p1[0] + p2[0] + p3[0]) / 3
    cy = (p1[1] + p2[1] + p3[1]) / 3
    return (cx, cy)


# bullets 
bullets=[]
enemy_bullets=[]
bullet_speed=12
enemy_bullet_speed=10
cooldown=400
lastshot=0
last_enemy_shot=0

#player assests
background=pygame.image.load("background.webp").convert_alpha()
background_edit=pygame.transform.scale(background,screen.get_size())
player_image_raw=pygame.image.load("main_player.png").convert_alpha()
player_image=pygame.transform.smoothscale(player_image_raw,(75,75))

enemy_image_raw=pygame.image.load("enemy.png").convert_alpha()
enemy_image=pygame.transform.smoothscale(enemy_image_raw,(75,75))

pygame.mixer.music.load("bg_music.mpeg")
pygame.mixer.music.set_volume(0.30)
pygame.mixer.music.play(-1)

bullet_audio=pygame.mixer.Sound("bullet.ogg")
bullet_audio.set_volume(0.10)

hit_audio=pygame.mixer.Sound("hit.wav")
hit_audio.set_volume(0.35)



while running:

    screen.blit(background_edit,(0,0))

    #cordinate of triangele
    cord=[      (x, y - 25),
                (x - 25, y + 25),
                (x + 25, y + 25)
            ]

    
    

    #enemy direction variable 
    centre=triangle_centroid(cord[0],cord[1],cord[2])
    player_x=centre[0]
    player_y=centre[1]
    
    current_time=pygame.time.get_ticks()
    for enemy in enemies:
        #enemy bullet
        if current_time-enemy[6]>=1200:
            #shoot bullet
            enemy[6]=current_time
            dx=-(enemy[0]-player_x)
            dy=-(enemy[1]-player_y)
            distance=math.hypot(dx,dy)
            if distance!=0:
                vx=dx/distance
                vy=dy/distance

                # Add random deviation
                vx += random.uniform(-0.15, 0.15)
                vy += random.uniform(-0.15, 0.15)

                vx=dx/distance #normalize again so that it doesnt change the speed
                vy=dy/distance

                # Apply speed
                vx *= enemy_bullet_speed
                vy *= enemy_bullet_speed


                enemy_bullets.append([enemy[0],enemy[1],vx,vy])
                bullet_audio.play()


        if current_time-enemy[4] >=2000:
            direction=random.choice([(1,0),(0,1),(0,-1),(-1,0),(1,1),(-1,-1),(-1,1),(1,-1)])
            
            #enemy cord
            
            enemy[3]=direction[1]
            enemy[2]=direction[0]
            enemy[4]=current_time

            # update enmy movement
        enemy[0]+=enemy[2]*enemy_speed
        enemy[1]+=enemy[3]*enemy_speed
        if enemy[0]<=25 or enemy[0]>=774:
            enemy[2]*=-1
        if enemy[1]<=25 or enemy[1]>=574:
            enemy[3]*=-1
        enemy[0]=max(25,min(enemy[0],775))
        enemy[1]=max(25,min(enemy[1],574))
        
        enemy_rect=enemy_image.get_rect(center=(enemy[0],enemy[1]))
        screen.blit(enemy_image,enemy_rect)






    

    # Check which keys are being held
    keys = pygame.key.get_pressed()
    #if 0<=x<=800 and 0<=y<=600:
    if keys[pygame.K_RIGHT]:
        x += speed
    
    if keys[pygame.K_LEFT]:
        x -= speed
    
    if keys[pygame.K_UP]:
        y -= speed
    
    if keys[pygame.K_DOWN]:
        y += speed
    
    x = max(25, min(x, 775))
    y = max(25, min(y, 575))   
        
    # geting pos of mouse 

    mouse_x,mouse_y=pygame.mouse.get_pos()

    # getting direction 
    dx=mouse_x-player_x
    dy=mouse_y-player_y
    angle=math.atan2(dy,dx)
    rotate=angle+math.pi/2
    
    
    # movement
    roated_points=[]
    for px,py in cord:
        localx=px-player_x
        localy=py-player_y
        rx,ry=rotation(localx,localy,rotate)
        roated_points.append((player_x+rx,player_y+ry))

    rotated_image=pygame.transform.rotate(
        player_image,
        -math.degrees(rotate)
    )

    player_rect=rotated_image.get_rect(center=(player_x,player_y))

    #getting bullests
    # 
    distance=math.hypot(dy,dx)
    if distance !=0:

        vx=(dx/distance)*bullet_speed
        vy=(dy/distance)*bullet_speed

    for event in pygame.event.get():
    
        if event.type == pygame.QUIT:
            running = False


        if event.type==pygame.MOUSEBUTTONDOWN:
            if event.button==1:
                newshot=pygame.time.get_ticks()
                if newshot-lastshot>=cooldown:
                    lastshot=newshot
                    
                    nosex,nosey=roated_points[0]
                    bullets.append([nosex,nosey,vx,vy])
                    bullet_audio.play()
                    
    new_bullets=[]
    #new_enemy=[]
    for bullet in bullets:
        bullet[0]+=bullet[2]
        bullet[1]+=bullet[3]
        hit=False
        if 0<=bullet[0]<=800 and 0<=bullet[1]<=600:
            
            for enemy in enemies:
                distance = math.hypot(bullet[0]-enemy[0],bullet[1]-enemy[1])
                if distance <= 25 :
                    
                    enemy[5]-=1
                    hit=True
                    hit_audio.play()
                    continue
                
                
            if hit !=True:
                new_bullets.append(bullet)      

    bullets=new_bullets


    new_enemy_bullets = []

    for bullet in enemy_bullets:
        bullet[0] += bullet[2]
        bullet[1] += bullet[3]

        if 0 <= bullet[0] <= 800 and 0 <= bullet[1] <= 600:
            distance = math.hypot(bullet[0]-player_x,bullet[1]-player_y)
            hit =False
            if distance < 20:
                hit = True
                
                hit_audio.play()
                player_health-=1
                print(player_health)
                continue
                
            if hit==False:
                new_enemy_bullets.append(bullet)

    enemy_bullets = new_enemy_bullets      
                
            

    
    enemies=[enemy for enemy in enemies if enemy[5]>0]
    
        

    
    
              
    # Draw background
    

    # Draw triangle
    '''pygame.draw.polygon(
        screen,
        "red",
        roated_points
         ) '''

    #replacing player triangle with 
    screen.blit(rotated_image,player_rect)

    for bullet in bullets:
        pygame.draw.circle(screen,'red',(int(bullet[0]),int(bullet[1])),5)

    #enemy bullets
    for bullet in enemy_bullets:
        pygame.draw.circle(screen,'blue',(int(bullet[0]),int(bullet[1])),5)

    
    
    pygame.display.flip()
    clock.tick(60)

    
pygame.quit()



