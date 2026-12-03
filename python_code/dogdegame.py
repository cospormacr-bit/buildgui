import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT=600,700
screen=pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dogde Game")

clock=pygame.time.Clock()
FPS=60

WHITE=(200,125,55)
BLACK=(230,100,45)

player_img=pygame.Surface((50,50))
player_img.fill((0,150,75))

asteroid_img=pygame.Surface((50,50))
asteroid_img.fill((25,0,50))

player=pygame.Rect(WIDTH//2-25, HEIGHT-100,50,50)
player_speed=6

asteroids=[]
ASTEROID_SPEED=4
SPAWN_EVENT=pygame.USEREVENT+1
pygame.time.set_timer(SPAWN_EVENT,800)

start_time=pygame.time.get_ticks()

def draw_text(text, size, color, x, y):
    font=pygame.font.Font(None,size)
    label=font.render(text,True,color)
    screen.blit(label,(x,y))

def game_over():
    screen.fill(BLACK)
    draw_text("GAME OVER",80, WHITE,WIDTH//2-180,HEIGHT//2-50)
    draw_text("Press R To Restart",40,WHITE,WIDTH//2-150,HEIGHT//2+20)
    pygame.display.update()

    waiting=True
    while waiting:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_r:
                    main()

def main():
    global asteroids
    asteroids = []

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type==SPAWN_EVENT:
                x=random.randint(0,WIDTH-50)
                asteroid=pygame.Rect(x,-100,50,50)
                asteroid=pygame.Rect(x, -100, 50, 50)
                asteroids.append(asteroid)

        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left>0:
            player.x-=player_speed
        if keys[pygame.K_RIGHT] and player.right<WIDTH:
            player.x += player_speed

        for a in asteroids:
            a.y+=ASTEROID_SPEED

        if pygame.time.get_ticks()-start_time >1000:
            for a in asteroids:
                if player.colliderect(a):
                    game_over()

        screen.fill(BLACK)
        screen.blit(player_img,(player.x,player.y))

        for a in asteroids:
            screen.blit(asteroid_img,(a.x,a.y))

        pygame.display.update()

main()
