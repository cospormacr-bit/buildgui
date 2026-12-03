import pygame
import random

pygame.init()

W, H = 700, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Car Dodge")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

def reset():
    global player_x, score, speed, enemy_cars, game_over

    player_x = W // 2
    score = 0
    speed = 6
    game_over = False

    enemy_cars = []

    for _ in range(5):
        enemy_cars.append([
            random.randint(140, 560),
            random.randint(-700, -100)
        ])

reset()

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset()

    keys = pygame.key.get_pressed()

    if not game_over:

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= 7

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += 7

        player_x = max(140, min(560, player_x))

        player = pygame.Rect(player_x-20, H-80, 40, 70)

        for car in enemy_cars:

            car[1] += speed

            if car[1] > H + 80:
                car[0] = random.randint(140, 560)
                car[1] = random.randint(-400, -100)

                score += 1

                if score % 10 == 0:
                    speed += 0.5

            enemy = pygame.Rect(car[0]-20, car[1]-35, 40, 70)

            if player.colliderect(enemy):
                game_over = True

            screen.fill((20, 120, 20))

    pygame.draw.rect(screen, (70, 70, 70), (100, 0, 500, H))

    pygame.draw.line(screen, (255,255,0), (100,0), (100,H), 4)
    pygame.draw.line(screen, (255,255,0), (600,0), (600,H), 4)

    for y in range(0, H, 40):
        pygame.draw.rect(screen, (255,255,255), (345, y, 10, 20))

    pygame.draw.rect(screen, (40,120,255),
                     (player_x-20, H-80, 40, 70))

    pygame.draw.rect(screen, (180,220,255),
                     (player_x-12, H-65, 24, 20))

    pygame.draw.circle(screen, (20,20,20),
                       (player_x-12, H-12), 6)
    pygame.draw.circle(screen, (20,20,20),
                       (player_x+12, H-12), 6)

    for x, y in enemy_cars:

        pygame.draw.rect(screen, (220,40,40),
                         (x-20, y-35, 40, 70))

        pygame.draw.rect(screen, (220,240,255),
                         (x-12, y-20, 24, 18))

        pygame.draw.circle(screen, (20,20,20),
                           (x-12, y+30), 6)
        pygame.draw.circle(screen, (20,20,20),
                           (x+12, y+30), 6)

    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (15,15))

    if game_over:

        t1 = font.render("GAME OVER", True, (255,50,50))
        t2 = font.render("Press R to Restart", True, (255,255,255))

        screen.blit(t1, (W//2 - t1.get_width()//2, 180))
        screen.blit(t2, (W//2 - t2.get_width()//2, 220))

    pygame.display.flip()

pygame.quit()