import pygame
import time

pygame.init()

# Screen size
WIDTH = 600
HEIGHT = 600
display_surface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Birthday Greeting Card")

# Load and scale images
image1 = pygame.image.load("images/backgroundtwo.jpg")
image1 = pygame.transform.scale(image1, (WIDTH, HEIGHT))

image2 = pygame.image.load("images/backgroundtwo.jpg")
image2 = pygame.transform.scale(image2, (WIDTH, HEIGHT))

image3 = pygame.image.load("images/backgroundthree.jpg")
image3 = pygame.transform.scale(image3, (WIDTH, HEIGHT))

image4 = pygame.image.load("images/flower.png")
image4 = pygame.transform.scale(image4, (WIDTH, HEIGHT))

# Fonts
font1 = pygame.font.SysFont("Times New Roman", 72)
font2 = pygame.font.SysFont("Arial", 36)
font3 = pygame.font.SysFont("Arial", 45)

# Text
text1 = font1.render("Happy", True, (0, 0, 0))
text2 = font1.render("Birthday", True, (0, 0, 0))
text3 = font2.render("Wish you a bright future ahead", True, (0, 0, 0))
text4 = font3.render("Here Take This!", True, (0,0,0))

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Screen 1
    display_surface.blit(image1, (0, 0))
    display_surface.blit(text1, (210, 180))
    display_surface.blit(text2, (160, 260))
    pygame.display.update()
    time.sleep(2)

    # Screen 2
    display_surface.blit(image2, (0, 0))
    display_surface.blit(text3, (80, 260))
    pygame.display.update()
    time.sleep(2)

    # Screen 3
    display_surface.blit(image3, (0, 0))
    pygame.display.update()
    time.sleep(2)

    # Screen 4
    display_surface.blit(image4, (0, 0))
    display_surface.blit(text4, (0,0))
    pygame.display.update()
    time.sleep(2)

pygame.quit()
