import pygame,random,sys,time
pygame.init()

WIDTH = 1000
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Zuko Game")
run = True

background = pygame.image.load("zuko_game/images/background.png")
zuko = pygame.image.load("zuko_game/images/zuko.png")
zuko_x = WIDTH/2
zuko_y = HEIGHT-130
zuko = pygame.transform.scale(zuko,(100,140))
bullet = pygame.image.load("zuko_game/images/bullet.png")
ship = pygame.image.load("zuko_game/images/ship.png")
bulletx = zuko_x
bullety = zuko_y
bullet_move = False

ships = []
bullet_velocity = 2

def create_ships():
    ship_amount = 6
    for i in range(ship_amount):
        x = WIDTH/ship_amount*i+40
        y = 0
        ships.append([x,y])


def draw_window():
    screen.blit(background,(0,0))
    screen.blit(zuko,(zuko_x,zuko_y))

    if bullet_move:
        screen.blit(bullet,(bulletx,bullety))

    for i in ships:
        screen.blit(ship,(i[0],i[1]))

create_ships()

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False

        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_SPACE:
                if not bullet_move:
                    bulletx = zuko_x
                    bullety = zuko_y
                    bullet_move = True

    font = pygame.font.SysFont("arial", 80)
    if len(ships) == 0:
        win_text = font.render("You Win", True, "blue")
        screen.fill("black")
        screen.blit(win_text, (380, 350))
        pygame.display.update()
        time.sleep(3)
        run = False
        
    for i in ships[:]:
        ship_speed = [0.1,0.3]
        i[1] += random.choice(ship_speed)/4
        
        shiprect = pygame.Rect(i[0],i[1],60,60)
        bulletrect = pygame.Rect(bulletx,bullety,20,40)
        zukorect = pygame.Rect(zuko_x, zuko_y, 100, 140)

        if bullet_move and shiprect.colliderect(bulletrect):
            ships.remove(i)
            bullet_move = False
        
        if zukorect.colliderect(shiprect):
            gameover_text = font.render("You Lose", True, "red")
            screen.fill("black")
            screen.blit(gameover_text, (380, 350))
            pygame.display.update()
            time.sleep(3)
            run = False
     
    if bullet_move:
        bullety -= bullet_velocity
        if bullety < 0:
            bullet_move = False

    keypress = pygame.key.get_pressed()

    if keypress[pygame.K_RIGHT]:
        zuko_x += 0.3

    if keypress[pygame.K_LEFT]:
        zuko_x -= 0.3

    draw_window()
    
    pygame.display.update()