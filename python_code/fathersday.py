#importing the pygame and time liberate
import pygame
import time

#initalize the pygame module
pygame.init()
screen=pygame.display.set_mode((1152,600))
image=pygame.image.load("images/bluebg.jpg")
screen.fill((255,255,255))
#place the image at ((0,0))
screen.blit(image,(0,0))
pygame.display.update()
##image 2

image=pygame.image.load("images/fatherdai.jpg")
#load the font and write text with that font
font=pygame.font.SysFont("Times New Roman",36)
text=font.render("To my hero:",True,(0,100,150))
#fill the screen with colour
screen.fill((255,255,255))
#place the image at (0,0)
screen.blit(image,(0,0))
#place the txt at (250,250)
screen.blit(text,(300,375))
pygame.display.update()
#sleep for 2 mili secs
time.sleep(4)
image=pygame.image.load("images/DadHeroes.png")
screen.blit(image,(0,0))
pygame.display.update()
time.sleep(4)
#below code for image 3 with nickname 3.............
image=pygame.image.load("images/birthday cake.png")
font=pygame.font.SysFont("Times New Roman",36)
text=font.render("Love You Dad",True,(0,225,0))
screen.fill((255,255,255))
screen.blit(image,(0,0))
screen.blit(text,(250,0))
pygame.display.update()
time.sleep(4)
#below code for image 4 with nickname 4..........
image=pygame.image.load("images/flower.png")
font=pygame.font.SysFont("Times New Roman",36)
text=font.render("Infinity Times..",True,(0,0,0))
screen.fill((255,255,255))
screen.blit(image,(0,0))
screen.blit(text,(250,250))
pygame.display.update()
time.sleep(4)

#like you can create any number of images................