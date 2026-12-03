import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Escape the Ghost")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
DARK_GREY = (30, 30, 30)

# Clock for FPS control
clock = pygame.time.Clock()

# Player settings
player_size = 40
player_speed = 5
player = pygame.Rect(WIDTH // 2, HEIGHT // 2, player_size, player_size)

# Ghost settings
ghost_size = 50
ghost_speed = 2
ghost = pygame.Rect(random.randint(0, WIDTH - ghost_size),
                    random.randint(0, HEIGHT - ghost_size),
                    ghost_size, ghost_size)

# Font for messages
font = pygame.font.SysFont("Arial", 36)

# Darkness overlay
darkness = pygame.Surface((WIDTH, HEIGHT))
darkness.fill(BLACK)
darkness.set_alpha(200)  # Transparency

# Game state
game_over = False

def draw_text(text, color, y_offset=0):
    """Draw centered text on the screen."""
    render = font.render(text, True, color)
    rect = render.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(render, rect)

def reset_game():
    """Reset player and ghost positions."""
    global player, ghost, game_over
    player.x, player.y = WIDTH // 2, HEIGHT // 2
    ghost.x = random.randint(0, WIDTH - ghost_size)
    ghost.y = random.randint(0, HEIGHT - ghost_size)
    game_over = False

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if game_over and event.type == pygame.KEYDOWN:
            reset_game()

    if not game_over:
        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed
        if keys[pygame.K_UP] and player.top > 0:
            player.y -= player_speed
        if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
            player.y += player_speed

        # Ghost movement (chasing player)
        if ghost.x < player.x:
            ghost.x += ghost_speed
        if ghost.x > player.x:
            ghost.x -= ghost_speed
        if ghost.y < player.y:
            ghost.y += ghost_speed
        if ghost.y > player.y:
            ghost.y -= ghost_speed

        # Collision detection
        if player.colliderect(ghost):
            game_over = True

    # Drawing
    screen.fill(DARK_GREY)
    pygame.draw.rect(screen, WHITE, player)  # Player
    pygame.draw.rect(screen, RED, ghost)     # Ghost
    screen.blit(darkness, (0, 0))            # Darkness effect

    if game_over:
        draw_text("You were caught!", RED)
        draw_text("Press any key to restart", WHITE, 50)

    pygame.display.flip()
    clock.tick(60)