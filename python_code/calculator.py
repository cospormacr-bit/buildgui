from turtle import Screen
import pgzrun
import pygame

WIDTH=350
HEIGHT=420

BUTTON_W=70
BUTTON_H=60
PADDING=10

BG=(61,67,210)
BTN=(30,45,10)
BTN_HOVER=(90,90,90)
TEXT_COLOR="CRIMSON"

display_value=""

buttons=[]

labels=[
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0","C","=","+"]
]

def create_buttons():
    y=100
    for row in labels:
        x=PADDING
        for label in row:
            rect=rect((x,y),(BUTTON_W,BUTTON_H))
            buttons.append({"rect":rect,"label":label})
            x +=BUTTON_W+PADDING
        y +=BUTTON_H+PADDING

create_buttons()

def draw():
    Screen.fill(BG)

    Screen.draw.filled_rect(rect(10,20,280,60),(20,20,20))
    Screen,draw.text(
        display_value,
        topleft=(20,30),
        fontsize=40
        color=TEXT_COLOR
    )

    for btn in buttons:
        rect+btn{"rect"}

        color=BTN_HOVER if rect.collidepoint(pygame.mouse.get_pos()) else BTN
        screen.draw.filled_rect(rect,color)

        screen.draw.text(
            btn["label"]
            center=rect.center,
            fontsize=32
            color=TEXT_COLOR
        )

def on_mouse_down(pos):
    global display_value

    for btn in buttons:
        if btn["rect"],collidepoint(pos):
            value=btn["label"]

            if value=="C"
                display_vlaue=""
            elif value=="=":
                try:
                    display_value=str(eval(display_value))
                except:
                    display_value="Error"
            else:
                display_value+=value

pgzrun.go()