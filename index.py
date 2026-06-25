import pygame,random,sys
pygame.init()

WIDTH = 1000
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Zuko Game")
run = True

background = pygame.image.load("zuko_game/images/background.png")
zuko = pygame.image.load("zuko_game/images/zuko.png")
zuko_x = 100
zuko_y = HEIGHT-130
zuko = pygame.transform.scale(zuko,(100,140))
bullet = pygame.image.load("zuko_game/images/bullet.png")
ship = pygame.image.load("zuko_game/images/ship.png")

ships = []

def create_ships():
    ship_speed = random.randint(3,8)
    ship_amount = 6
    for i in range(ship_amount):
        x = WIDTH/ship_amount*i+40
        y = HEIGHT-HEIGHT-100
        ships.append([x,y])
        screen.blit(ship,(x,y))
       
while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False

    screen.blit(background,(0,0))

    screen.blit(zuko,(zuko_x,zuko_y))
    keypress = pygame.key.get_pressed()
    if keypress[pygame.K_RIGHT]:
        zuko_x += 0.3
    if keypress[pygame.K_LEFT]:
        zuko_x -= 0.3

    create_ships()
    pygame.display.update()