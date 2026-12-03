#import the pygame zero libary
import pgzrun
from random import randint

#pygame standard for deciding the title of your game window
TITLE="Snipe The Alien"
#pygame standard for deciding the width and height fro your game window in pixels
WIDTH=750
HEIGHT=750

#variable to store the message displayed on your screen
message=""

#actor is built-in object in pgzero
#interacts with other actors, move around on the screen
#similarto sprite in scratch
alien=Actor("alien")
#alien.pos=50,50


#default function which will be called to update the screen
def draw():
    #screen is another built-in project
    screen.clear()
    screen.fill(color=(100,45,1))
    #place_alien()
    alien.draw()
    screen.draw.text(message, center=(400, 10), fontsize=30)

def place_alien():
    alien.x=randint(50, WIDTH-50)
    alien.y=randint(50, WIDTH-50)

def on_mouse_down(pos):
    #print("Hello World")
    global message
    if alien.collidepoint(pos):
        message="Nice Snipe"
        place_alien()
    else:
        message="You Missed Your Shot"

#this method needs to be called start processing
place_alien()
pgzrun.go()
