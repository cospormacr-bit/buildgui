import pygame
import random


pygame.init()


# Window
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Frog Jump")
clock = pygame.time.Clock()


# Colors
GRASS = (76, 175, 80)          
GRASS_DARK = (56, 142, 60)    

ROAD = (55, 55, 60)            
ROAD_EDGE = (90, 90, 95)       

LANE_LINE = (245, 235, 110)    

SKY = (135, 206, 250)         
GOAL = (100, 181, 246)

CAR_RED = (231, 76, 60)
CAR_BLUE = (52, 152, 219)
CAR_ORANGE = (243, 156, 18)
CAR_PURPLE = (155, 89, 182)

WHITE = (245, 245, 245)
BLACK = (35, 35, 35)

TEXT = (255, 255, 255)

font = pygame.font.SysFont(None, 40)


# Player (frog)
frog = pygame.Rect(WIDTH//2 - 20, HEIGHT - 60, 40, 40)
frog_speed = 50


# Car lanes
lanes = [120, 220, 320, 420, 520]
cars = []


for i, y in enumerate(lanes):
    for j in range(3):
        x = random.randint(0, WIDTH)
        speed = random.choice([3, 4, 5]) * (1 if i % 2 == 0 else -1)
        cars.append([pygame.Rect(x + j*220, y, 70, 40), speed])


score = 0
running = True
game_over = False


while running:
    clock.tick(60)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_LEFT:
                frog.x -= frog_speed
            elif event.key == pygame.K_RIGHT:
                frog.x += frog_speed
            elif event.key == pygame.K_UP:
                frog.y -= frog_speed
            elif event.key == pygame.K_DOWN:
                frog.y += frog_speed


    if not game_over:
        # Keep frog inside screen
        frog.x = max(0, min(WIDTH - frog.width, frog.x))
        frog.y = max(0, min(HEIGHT - frog.height, frog.y))


        # Move cars
        for car, speed in cars:
            car.x += speed


            if speed > 0 and car.x > WIDTH:
                car.x = -80
            elif speed < 0 and car.x < -80:
                car.x = WIDTH + 20


            # Collision
            if frog.colliderect(car):
                game_over = True


        # Reached top
        if frog.y < 40:
            score += 1
            frog.x = WIDTH//2 - 20
            frog.y = HEIGHT - 60


            # Increase difficulty
            for car in cars:
                if car[1] > 0:
                    car[1] += 0.2
                else:
                    car[1] -= 0.2


    # Draw background
    screen.fill(GRASS)


    # Draw road lanes
    for y in lanes:
        pygame.draw.rect(screen, ROAD, (0, y - 20, WIDTH, 80))
        pygame.draw.rect(screen, ROAD_EDGE, (0, y - 20, WIDTH, 4))
        pygame.draw.rect(screen, ROAD_EDGE, (0, y + 56, WIDTH, 4))
        for x in range(0, WIDTH, 60):
            pygame.draw.rect(screen, LANE_LINE, (x, y + 17, 35, 5), border_radius=2)


    # Draw goal area
    pygame.draw.rect(screen, GOAL, (0, 0, WIDTH, 60))


    # Draw cars
    for car, speed in cars:
        car_colors = [CAR_RED, CAR_BLUE, CAR_ORANGE, CAR_PURPLE]
        pygame.draw.rect(screen, color, car, border_radius=8)
        pygame.draw.circle(screen, BLACK, (car.x + 15, car.y + 35), 6)
        pygame.draw.circle(screen, BLACK, (car.x + 55, car.y + 35), 6)


    # Draw frog
    pygame.draw.ellipse(screen, GRASS_DARK, frog)
    pygame.draw.ellipse(screen, (120, 220, 120),
                        (frog.x + 6, frog.y + 6, 28, 22))
    pygame.draw.circle(screen, WHITE, (frog.x + 12, frog.y + 11), 5)
    pygame.draw.circle(screen, WHITE, (frog.x + 28, frog.y + 11), 5)

    pygame.draw.circle(screen, BLACK, (frog.x + 12, frog.y + 11), 2)
    pygame.draw.circle(screen, BLACK, (frog.x + 28, frog.y + 11), 2)


    # Score
    score_text = font.render(f"Score: {score}", True, TEXT)
    screen.blit(score_text, (10, 10))


    if game_over:
        over = font.render("GAME OVER!", True, WHITE)
        retry = font.render("Close window to exit", True, WHITE)


        screen.blit(over, (WIDTH//2 - over.get_width()//2, HEIGHT//2 - 40))
        screen.blit(retry, (WIDTH//2 - retry.get_width()//2, HEIGHT//2 + 10))


    pygame.display.flip()


pygame.quit()