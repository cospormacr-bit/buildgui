import pygame
pygame.init()
screen= pygame.display.set_mode((700,800))
screen.fill((255,255,255))
pygame.display.update()
audi=pygame.image.load("images/audi.png")
lamborghini=pygame.image.load("images/lamborghini.png")
porsche=pygame.image.load("images/porsche.png")
mercedes=pygame.image.load("images/mercedese.png")
volvo=pygame.image.load("images/volvo.png")
minicooper=pygame.image.load("images/minicooper.png")
screen.blit(audi, (150,100))
screen.blit(lamborghini, (150,200))
screen.blit(porsche, (150,350))
screen.blit(mercedes, (150,450))
screen.blit(volvo, (150,550))
screen.blit(minicooper, (150,650))
font=pygame.font.SysFont("Comic Sans", 36)
text=font.render("Audi",True,(0,0,0))
text1=font.render("Merecedes",True, (0,0,0))
text2=font.render("Lamborghini",True, (0,0,0))
text3=font.render("Porsche",True, (0,0,0))
text4=font.render("Mini Cooper",True, (0,0,0))
text5=font.render("Volvo",True, (0,0,0))
screen.blit(text, (350,100))

screen.blit(text1, (350,200))
screen.blit(text2, (350,350))
screen.blit(text3, (350,450))
screen.blit(text4, (350,550))
screen.blit(text5, (350,650))
pygame.display.update()

while 1:

    event = pygame.event.poll()
    
    if event.type == pygame.MOUSEBUTTONDOWN:
        pos = pygame.mouse.get_pos()
        pygame.draw.circle(screen,
            (0,0,0) , (pos), 20, 0)
        pygame. display.update()
    elif event.type == pygame.MOUSEBUTTONUP:
        pos2 = pygame.mouse.get_pos()
        pygame.draw.line(screen, (0,0,0), (pos), (pos2), 5)
        pygame.draw.circle(screen,
            (0,0,0) ,(pos2), 20, 0)
        pygame.display.update()

score = 0

def game_over():
    global is_game_over, time_left, question

    is_game_over = True
    time_left = 0
    msg = f"Game Over!\nYou got {score} correct!"
    question = [msg, "-", "-", "-", "-", "5"]