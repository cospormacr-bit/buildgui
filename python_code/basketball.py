import pygame
import random

pygame.init()

WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Falling Stars")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (20, 20, 20)

basket = pygame.Rect(WIDTH // 2 - 50, HEIGHT - 40, 100, 20)
basket_speed = 10

star = pygame.Rect(random.randint(20, WIDTH - 20), 0, 20, 20)
star_speed = 3

score = 0
font = pygame.font.SysFont(None, 36)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket.left > 0:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT] and basket.right < WIDTH:
        basket.x += basket_speed

    star.y += star_speed

    if basket.colliderect(star):
        score += 1
        star.x = random.randint(20, WIDTH - 20)
        star.y = 0
        star_speed += 0.2

    if star.y > HEIGHT:
        star.x = random.randint(20, WIDTH - 20)
        star.y = 0

    screen.fill(BLACK)

    pygame.draw.rect(screen, GREEN, basket)

    pygame.draw.circle(screen, RED, star.center, 10)

    score_text = font.render(f"How Many Stars You Have Gotten: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
