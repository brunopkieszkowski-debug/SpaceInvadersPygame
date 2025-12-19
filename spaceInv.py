import pygame
import random
import sys
import os
import math
from pygame.locals import *

pygame.init()

#Colors
back = (40,19,13)
red = (255, 51, 51)
white = (255,255,255)
orange = (255,102,51)
yellow = (255,192,51)
green = (151,255,51)
teal = (51,255,137)
black = (0,0,0)

#Fonts
Big_font = pygame.font.Font("freesansbold.ttf", 30)


#Win
clock = pygame.time.Clock()
winw, winh = 900, 700
win = pygame.display.set_mode((winw,winh))
pygame.display.set_caption("FlappyBird")

#images
bloop = pygame.image.load('/home/bronu/pythons/pygame/sprites/Bloop.png').convert_alpha()
bloopframe1 = pygame.image.load('/home/bronu/pythons/pygame/sprites/BloopFrame1.png').convert_alpha()
bloopframe2 = pygame.image.load('/home/bronu/pythons/pygame/sprites/BloopFrame2.png').convert_alpha()
bloopframe3 = pygame.image.load('/home/bronu/pythons/pygame/sprites/BloopFrame3.png').convert_alpha()
ship = pygame.image.load('/home/bronu/pythons/pygame/sprites/BigShip.png').convert_alpha()
lazer = pygame.image.load('/home/bronu/pythons/pygame/sprites/Lazer.png').convert_alpha()

#AnimationArrays
IdleBloop = [bloop,bloopframe1,bloopframe3,bloopframe1]
#Funcs

def shootcheck():
    global ShootTimer
    global ShootTime
    if ShootTimer == True:
        ShootTime += 1
        if ShootTime >= 75:
            ShootTimer = False
            ShootTime = 0
    
#Vars
#Ship vars
px = 450
py = 650
pxsp = 0

#star vars
starcol = white
starsize = random.randint(1,10)
starsizerect=(starsize,starsize)
starx = random.randint(1,(winw-20))
stary = random.randint(1,(winh-20))
starSpeed = 1.5

#bloop vars
squidx = 80
squidy = 50
bloopSpeedx = .2
bloopSpeedy = .2
currentspritebloop=0


Lose = False
Win = False
score=0

#Timers
TotalTime=0

ShootTimer=False
ShootTime =0        

BloopMoveTimer=False
BloopMoveTime = 0

BloopAnimationTimer = 0 

BloopShootTimer = 0
#Classes

#Bloops
bloops = []
class Bloop:
    def __init__(self, color, x, y, size):
        self.color = color
        self.x = x
        self.y = y
        self.size = size
    def draw(self):
        self.rect=pygame.draw.rect(win, self.color,((self.x,self.y),self.size))
    def move(self):
        global bloopSpeedx
        global bloopSpeedy
        global BloopMoveTimer
        global BloopMoveTime

                                        
        self.x += bloopSpeedx
        if BloopMoveTimer == True:
            self.y += bloopSpeedy
            BloopMoveTime += 1
            if BloopMoveTime >= 2500:
                BloopMoveTimer = False
                BloopMoveTime = 0
                
        elif self.x > (winw-60):
            BloopMoveTimer = True
            bloopSpeedx *= -1
        elif self.x < 10:
            BloopMoveTimer = True
            bloopSpeedx *= -1        
                
    def animate(self):
        global currentspritebloop
        global BloopAnimationTimer   
        win.blit(IdleBloop[currentspritebloop], ((Bloop.x-5),Bloop.y))
        BloopAnimationTimer += 1
        if BloopAnimationTimer == 600:
            currentspritebloop+=1
            if currentspritebloop > (len(IdleBloop)-1):
                currentspritebloop = 0
            BloopAnimationTimer = 0

    def shoot(self):
        pass
                 
        
    #Initializer    
for count in range(5):
    for count in range(8):
        bloopsize = (60,50)
        bloops.append(Bloop(black,squidx, squidy, bloopsize))
        squidx += 100
    squidx = 80
    squidy += 80



#Stars
stars=[]
class star:
    def __init__(self, color, x, y, size):
        self.color = color
        self.x = x
        self.y = y
        self.size = size
    def draw(self):
        self.rect=pygame.draw.rect(win, self.color, ((self.x,self.y), self.size))
    def move(self):
        self.y += starSpeed
        if self.y >= (winh - 20):
            self.y = 0
            self.x = random.randint(1,(winw-20)) 

    #initializer
for count in range(50):
    stars.append(star(starcol, starx, stary, starsizerect))
   # starsize = random.randint(1,10)
    starsize = random.randint(1,3)
    starsizerect=(starsize,starsize)
    starx = random.randint(1,(winw-20))
    stary = random.randint(1,(winh-20))

    
#ShipBullets
class Bullet(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        pygame.sprite.Sprite.__init__(self)
        #self.image = lazer
        self.image = pygame.Surface((17,20))
        self.image.fill(color)
        self.image = lazer
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)

    def update(self):
        self.rect.move_ip(0,-4)
        if self.rect.bottom < 0:
            self.kill()

bullets = pygame.sprite.Group()


#EnemyBullets
class BloopBullet(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((10,20))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)

    def update(self):
        self.rect.move_ip(0,4)
        #if self.rect.top < winh:
         #   self.kill()



bloopbullets = pygame.sprite.Group()
                
#Shapes
player = pygame.Rect(px, py, 25,25)


#main loop
run = True
while run:

    #MainTimer
    pygame.time.delay(10)
    TotalTime+=180
    Secs = math.floor((TotalTime / 10000)%60)
    Mins = math.floor((TotalTime / 10000 / 60))
    if Secs < 10:
        GameTime = (f"TIME: {Mins}:0{Secs}")
    else:
        GameTime = (f"TIME: {Mins}:{Secs}")
        

#Input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pxsp -= 4
            if event.key == pygame.K_RIGHT:
                pxsp += 4
            if ShootTimer == False and Lose == False:
                if event.key == pygame.K_UP:
                    bullet = Bullet(back, (player.x +17), (player.y-20))
                    bullets.add(bullet)
                    ShootTimer = True
                    
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                pxsp += 4
            if event.key == pygame.K_RIGHT:
                pxsp -= 4
    player.x += pxsp


                
    shootcheck()
    
    
#Class Functions    
    for Bloop in bloops[:]:
        Bloop.draw()
        Bloop.move()


    for BloopBullet in bloopbullets:
        BloopBullet.update()

    for star in stars:
        star.draw()
        star.move()

    bullets.update()
    bullets.draw(win)

    bloopbullets.update()
    bullets.draw(win)    

    for Bloop in bloops[:]:
        Bloop.animate()

    for bullet in bullets:
        for Bloop in bloops[:]:
            if bullet.rect.colliderect(Bloop):
                bullet.kill()
                bloops.remove(Bloop)
                score += 100
                bloopSpeedx *= 1.05
                #bloopSpeedy += 1
                                    
    for Bloop in bloops:
        if Bloop.rect.colliderect(player):
            Lose = True         

    
#DrawPlayer
    if Lose == False:
        pygame.draw.rect(win, black, player)
        win.blit(ship, ((player.x-11.33), (player.y-12)))
    
#Text    
    scory = Big_font.render(f"SCORE: {score}", True, white)
    win.blit(scory,(10,10))

    TIME = Big_font.render(GameTime, True, white)
    win.blit(TIME, (740,10))
        
    pygame.display.update()
    clock.tick(60)
    win.fill(black)
pygame.quit()
os.system('cls')
sys.exit()
