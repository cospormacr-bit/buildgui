
import pygame
import random
import math
import sys

pygame.init()

# ==========================================
# SETTINGS
# ==========================================

WIDTH, HEIGHT = 1100, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Five Nights at Freddy's - Night Shift")

clock = pygame.time.Clock()

FONT = pygame.font.SysFont("Arial", 20, bold=True)
SMALL = pygame.font.SysFont("Arial", 15)
BIG = pygame.font.SysFont("Arial", 65, bold=True)

BLACK = (0, 0, 0)
WHITE = (235, 235, 225)
RED = (190, 25, 20)
YELLOW = (240, 205, 110)
GREEN = (70, 220, 100)

# ==========================================
# GAME VARIABLES
# ==========================================

power = 100
hour = 12
night_timer = 0

left_door = False
right_door = False

left_light = False
right_light = False

camera = False
camera_room = 0

game_over = False
won = False

animatronics = {
    "Freddy": 0,
    "Bonnie": 0,
    "Chica": 0,
    "Foxy": 0
}

move_timer = 0
flicker = 0

rooms = [
    "SHOW STAGE",
    "DINING AREA",
    "WEST HALL",
    "EAST HALL",
    "PIRATE COVE",
    "SUPPLY ROOM"
]

colors = {
    "Freddy": (112, 73, 43),
    "Bonnie": (93, 53, 157),
    "Chica": (218, 183, 43),
    "Foxy": (157, 54, 42)
}

# ==========================================
# GRAPHICS HELPERS
# ==========================================

def draw_text(text, x, y, color=WHITE, size=20):
    font = pygame.font.SysFont("Arial", size, bold=True)
    image = font.render(str(text), True, color)
    screen.blit(image, (x, y))


def gradient(surface, rect, top, bottom):
    x, y, w, h = rect

    for i in range(h):
        amount = i / max(1, h)

        color = tuple(
            int(top[j] * (1-amount) + bottom[j] * amount)
            for j in range(3)
        )

        pygame.draw.line(
            surface, color,
            (x, y+i), (x+w, y+i)
        )


def noise(surface, amount=1000):
    for _ in range(amount):
        x = random.randrange(WIDTH)
        y = random.randrange(HEIGHT)

        brightness = random.randint(15, 65)

        pygame.draw.circle(
            surface,
            (brightness, brightness, brightness),
            (x, y), 1
        )


def draw_scanlines():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    for y in range(0, HEIGHT, 4):
        pygame.draw.line(
            overlay,
            (0, 0, 0, 45),
            (0, y), (WIDTH, y)
        )

    screen.blit(overlay, (0, 0))


# ==========================================
# ANIMATRONIC DRAWING
# ==========================================

def draw_animatronic(x, y, name, scale=1):

    s = scale
    color = colors[name]

    def rect(x1, y1, w, h, c):
        pygame.draw.rect(
            screen, c,
            (
                int(x+x1*s),
                int(y+y1*s),
                max(1, int(w*s)),
                max(1, int(h*s))
            )
        )

    def circle(x1, y1, radius, c):
        pygame.draw.circle(
            screen, c,
            (int(x+x1*s), int(y+y1*s)),
            max(1, int(radius*s))
        )

    # Metallic joint colour
    metal = (65, 65, 65)
    dark = (25, 22, 22)

    # Legs
    rect(-28, 90, 21, 65, color)
    rect(7, 90, 21, 65, color)

    # Leg joints
    circle(-17, 110, 10, metal)
    circle(17, 110, 10, metal)

    # Feet
    pygame.draw.ellipse(
        screen, dark,
        (int(x-40*s), int(y+140*s),
         int(45*s), int(22*s))
    )

    pygame.draw.ellipse(
        screen, dark,
        (int(x+2*s), int(y+140*s),
         int(45*s), int(22*s))
    )

    # Body
    pygame.draw.ellipse(
        screen, color,
        (int(x-48*s), int(y+25*s),
         int(96*s), int(105*s))
    )

    # Chest
    pygame.draw.ellipse(
        screen, tuple(max(0, c-30) for c in color),
        (int(x-32*s), int(y+43*s),
         int(64*s), int(72*s))
    )

    # Belly panels
    for i in range(3):
        pygame.draw.arc(
            screen, dark,
            (
                int(x-25*s),
                int(y+(52+i*17)*s),
                int(50*s),
                int(20*s)
            ),
            0, math.pi, max(1, int(2*s))
        )

    # Arms
    pygame.draw.ellipse(
        screen, color,
        (int(x-75*s), int(y+32*s),
         int(32*s), int(90*s))
    )

    pygame.draw.ellipse(
        screen, color,
        (int(x+43*s), int(y+32*s),
         int(32*s), int(90*s))
    )

    # Shoulder joints
    circle(-58, 48, 11, metal)
    circle(58, 48, 11, metal)

    # Elbow joints
    circle(-60, 105, 9, metal)
    circle(60, 105, 9, metal)

    # Hands
    circle(-60, 130, 14, color)
    circle(60, 130, 14, color)

    # Ears
    if name == "Freddy":
        pygame.draw.ellipse(
            screen, color,
            (int(x-38*s), int(y-76*s),
             int(28*s), int(45*s))
        )
        pygame.draw.ellipse(
            screen, color,
            (int(x+10*s), int(y-76*s),
             int(28*s), int(45*s))
        )

    elif name == "Bonnie":
        pygame.draw.ellipse(
            screen, color,
            (int(x-38*s), int(y-105*s),
             int(28*s), int(80*s))
        )
        pygame.draw.ellipse(
            screen, color,
            (int(x+10*s), int(y-105*s),
             int(28*s), int(80*s))
        )

    elif name == "Chica":
        pygame.draw.ellipse(
            screen, color,
            (int(x-40*s), int(y-65*s),
             int(25*s), int(35*s))
        )
        pygame.draw.ellipse(
            screen, color,
            (int(x+15*s), int(y-65*s),
             int(25*s), int(35*s))
        )

    else:
        pygame.draw.polygon(
            screen, color,
            [
                (int(x-35*s), int(y-20*s)),
                (int(x-50*s), int(y-100*s)),
                (int(x-10*s), int(y-55*s))
            ]
        )

        pygame.draw.ellipse(
            screen, color,
            (int(x+10*s), int(y-65*s),
             int(30*s), int(35*s))
        )

    # Head
    pygame.draw.ellipse(
        screen, color,
        (int(x-44*s), int(y-65*s),
         int(88*s), int(95*s))
    )

    # Muzzle
    muzzle = (180, 155, 125)

    if name == "Foxy":
        muzzle = (130, 75, 65)

    pygame.draw.ellipse(
        screen, muzzle,
        (int(x-27*s), int(y-5*s),
         int(54*s), int(38*s))
    )

    # Eyes
    for eye_x in [-16, 16]:

        circle(eye_x, -25, 11, WHITE)
        circle(eye_x, -25, 5, BLACK)

    # Eyebrows
    pygame.draw.line(
        screen, dark,
        (int(x-30*s), int(y-43*s)),
        (int(x-8*s), int(y-39*s)),
        max(1, int(5*s))
    )

    pygame.draw.line(
        screen, dark,
        (int(x+8*s), int(y-39*s)),
        (int(x+30*s), int(y-43*s)),
        max(1, int(5*s))
    )

    # Nose
    circle(0, 10, 8, dark)

    # Mouth
    rect(-23, 23, 46, 9, dark)

    # Teeth
    for tooth in range(5):
        rect(-18+tooth*9, 23, 5, 7, WHITE)

    # Freddy's hat
    if name == "Freddy":

        pygame.draw.rect(
            screen, BLACK,
            (int(x-20*s), int(y-83*s),
             int(40*s), int(12*s))
        )

        pygame.draw.rect(
            screen, BLACK,
            (int(x-13*s), int(y-112*s),
             int(26*s), int(32*s))
        )

        # Bowtie
        pygame.draw.polygon(
            screen, BLACK,
            [
                (int(x-20*s), int(y+38*s)),
                (int(x-3*s), int(y+48*s)),
                (int(x-20*s), int(y+58*s))
            ]
        )

        pygame.draw.polygon(
            screen, BLACK,
            [
                (int(x+20*s), int(y+38*s)),
                (int(x+3*s), int(y+48*s)),
                (int(x+20*s), int(y+58*s))
            ]
        )

    # Bonnie's bowtie
    if name == "Bonnie":

        pygame.draw.polygon(
            screen, RED,
            [
                (int(x-20*s), int(y+38*s)),
                (int(x), int(y+48*s)),
                (int(x-20*s), int(y+58*s))
            ]
        )

        pygame.draw.polygon(
            screen, RED,
            [
                (int(x+20*s), int(y+38*s)),
                (int(x), int(y+48*s)),
                (int(x+20*s), int(y+58*s))
            ]
        )

    # Chica's bib
    if name == "Chica":

        pygame.draw.rect(
            screen, WHITE,
            (int(x-32*s), int(y+42*s),
             int(64*s), int(40*s))
        )

        draw_text(
            "LET'S EAT!",
            int(x-27*s), int(y+52*s),
            RED, max(8, int(10*s))
        )

    # Foxy's eyepatch and hook
    if name == "Foxy":

        pygame.draw.circle(
            screen, BLACK,
            (int(x-16*s), int(y-25*s)),
            max(1, int(14*s))
        )

        pygame.draw.line(
            screen, WHITE,
            (int(x-28*s), int(y-40*s)),
            (int(x-5*s), int(y-10*s)),
            max(1, int(4*s))
        )

        pygame.draw.arc(
            screen, WHITE,
            (
                int(x+45*s),
                int(y+90*s),
                int(30*s),
                int(35*s)
            ),
            0, math.pi, max(1, int(5*s))
        )

    # Character label
    draw_text(
        name,
        int(x-35*s),
        int(y+170*s),
        WHITE,
        max(10, int(15*s))
    )


# ==========================================
# DOOR LIGHTS
# ==========================================

def draw_light(x, side):

    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    if side == "left":

        points = [
            (0, 150),
            (0, 440),
            (220, 390),
            (170, 180)
        ]

    else:

        points = [
            (WIDTH, 150),
            (WIDTH, 440),
            (880, 390),
            (930, 180)
        ]

    pygame.draw.polygon(
        overlay,
        (255, 220, 130, 65),
        points
    )

    screen.blit(overlay, (0, 0))


# ==========================================
# OFFICE
# ==========================================

def draw_office():

    # Wall
    gradient(
        screen,
        (0, 0, WIDTH, 440),
        (35, 34, 36),
        (12, 12, 16)
    )

    # Wall panels
    for x in range(0, WIDTH, 110):

        pygame.draw.line(
            screen, (48, 46, 45),
            (x, 0), (x, 440), 3
        )

    # Floor
    gradient(
        screen,
        (0, 440, WIDTH, 260),
        (48, 37, 29),
        (12, 10, 9)
    )

    # Floor tiles
    for x in range(0, WIDTH, 100):
        pygame.draw.line(
            screen, (75, 58, 44),
            (x, 440), (x-60, 700), 2
        )

    for y in range(470, 700, 55):
        pygame.draw.line(
            screen, (60, 45, 35),
            (0, y), (WIDTH, y), 2
        )

    # Back wall decoration
    pygame.draw.rect(
        screen, (20, 20, 22),
        (350, 30, 400, 100)
    )

    draw_text(
        "CELEBRATE!",
        450, 60, YELLOW, 30
    )

    # Doorways
    pygame.draw.rect(
        screen, (2, 2, 3),
        (0, 130, 180, 310)
    )

    pygame.draw.rect(
        screen, (2, 2, 3),
        (920, 130, 180, 310)
    )

    # Door frames
    pygame.draw.rect(
        screen, (65, 65, 68),
        (170, 120, 15, 330)
    )

    pygame.draw.rect(
        screen, (65, 65, 68),
        (915, 120, 15, 330)
    )

    # Hallway lights
    if left_light and not left_door:

        draw_light(0, "left")

        if animatronics["Bonnie"] >= 3:
            draw_animatronic(
                90, 260, "Bonnie", 0.85
            )

    if right_light and not right_door:

        draw_light(0, "right")

        if animatronics["Chica"] >= 3:
            draw_animatronic(
                1010, 260, "Chica", 0.85
            )

    # Metal doors
    if left_door:

        pygame.draw.rect(
            screen, (65, 67, 72),
            (0, 130, 180, 310)
        )

        for y in range(140, 440, 35):

            pygame.draw.line(
                screen, (105, 107, 110),
                (0, y), (180, y), 3
            )

        draw_text("LEFT DOOR", 25, 270)

    if right_door:

        pygame.draw.rect(
            screen, (65, 67, 72),
            (920, 130, 180, 310)
        )

        for y in range(140, 440, 35):

            pygame.draw.line(
                screen, (105, 107, 110),
                (920, y), (1100, y), 3
            )

        draw_text("RIGHT DOOR", 930, 270)

    # Door control panels
    pygame.draw.rect(
        screen, (45, 45, 48),
        (185, 230, 45, 130)
    )

    pygame.draw.rect(
        screen, (45, 45, 48),
        (870, 230, 45, 130)
    )

    # Left panel buttons
    pygame.draw.circle(
        screen,
        RED if left_door else GREEN,
        (207, 260), 13
    )

    pygame.draw.circle(
        screen,
        YELLOW if left_light else (75, 75, 65),
        (207, 320), 13
    )

    # Right panel buttons
    pygame.draw.circle(
        screen,
        RED if right_door else GREEN,
        (892, 260), 13
    )

    pygame.draw.circle(
        screen,
        YELLOW if right_light else (75, 75, 65),
        (892, 320), 13
    )

    # Desk
    pygame.draw.rect(
        screen, (55, 32, 22),
        (260, 515, 580, 100)
    )

    pygame.draw.rect(
        screen, (30, 19, 15),
        (280, 600, 540, 100)
    )

    # Desk edge
    pygame.draw.line(
        screen, (120, 75, 45),
        (260, 515), (840, 515), 5
    )

    # Papers
    pygame.draw.rect(
        screen, (180, 175, 155),
        (360, 490, 90, 45)
    )

    pygame.draw.line(
        screen, (60, 60, 60),
        (370, 500), (430, 500), 2
    )

    pygame.draw.line(
        screen, (60, 60, 60),
        (370, 510), (425, 510), 2
    )

    # Fan
    angle = pygame.time.get_ticks() / 120

    pygame.draw.circle(
        screen, (75, 75, 78),
        (560, 475), 18
    )

    for i in range(3):

        a = angle + i * 2.1

        end_x = 560 + math.cos(a) * 65
        end_y = 475 + math.sin(a) * 65

        pygame.draw.line(
            screen, (95, 95, 100),
            (560, 475),
            (int(end_x), int(end_y)),
            12
        )

    pygame.draw.circle(
        screen, (155, 155, 155),
        (560, 475), 8
    )

    # Office lighting
    vignette = pygame.Surface(
        (WIDTH, HEIGHT), pygame.SRCALPHA
    )

    pygame.draw.rect(
        vignette,
        (0, 0, 0, 70),
        (0, 0, WIDTH, HEIGHT)
    )

    pygame.draw.ellipse(
        vignette,
        (0, 0, 0, 0),
        (250, 100, 600, 500)
    )

    screen.blit(vignette, (0, 0))

    # HUD
    draw_text(
        f"POWER: {int(power)}%",
        20, 15, WHITE, 24
    )

    draw_text(
        f"{hour if hour == 12 else hour-12} AM",
        970, 15, WHITE, 27
    )

    draw_text(
        "USAGE: " + "|" * min(5, usage_level()),
        20, 48, GREEN, 17
    )


def usage_level():

    value = 1

    if left_door:
        value += 1

    if right_door:
        value += 1

    if left_light:
        value += 1

    if right_light:
        value += 1

    if camera:
        value += 1

    return value


# ==========================================
# CAMERA SYSTEM
# ==========================================

def draw_camera():

    screen.fill((5, 8, 6))

    # Room
    pygame.draw.rect(
        screen, (35, 39, 33),
        (80, 100, 940, 500)
    )

    # Walls
    for x in range(80, 1020, 100):

        pygame.draw.line(
            screen, (60, 63, 54),
            (x, 100), (x, 600), 2
        )

    # Floor
    pygame.draw.rect(
        screen, (15, 17, 14),
        (80, 450, 940, 150)
    )

    # Camera static
    for _ in range(350):
        x = random.randint(80, 1019)
        y = random.randint(100, 599)

        shade = random.randint(30, 90)

        screen.set_at(
            (x, y),
            (shade, shade, shade)
        )

    draw_text(
        "CAM " + str(camera_room+1),
        20, 20, GREEN, 30
    )

    draw_text(
        rooms[camera_room],
        390, 25, WHITE, 30
    )

    # Characters in the selected room
    for name, position in animatronics.items():

        if position == camera_room:

            draw_animatronic(
                540, 300,
                name, 1.4
            )

    # Camera interface
    pygame.draw.rect(
        screen, (10, 10, 10),
        (0, 620, WIDTH, 80)
    )

    draw_text(
        "1-6: CHANGE CAMERA",
        30, 645, GREEN, 20
    )

    draw_text(
        "C: CLOSE MONITOR",
        790, 645, WHITE, 20
    )

    draw_scanlines()


# ==========================================
# JUMPSCARE SCREEN
# ==========================================

def draw_jumpscare():

    screen.fill((15, 0, 0))

    name = random.choice(
        ["Freddy", "Bonnie", "Chica", "Foxy"]
    )

    draw_animatronic(
        550, 290, name, 2.0
    )

    # Red flash
    if pygame.time.get_ticks() % 300 < 150:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT), pygame.SRCALPHA
        )

        overlay.fill((120, 0, 0, 65))
        screen.blit(overlay, (0, 0))

    draw_scanlines()


# ==========================================
# MAIN GAME LOOP
# ==========================================

running = True
jumpscare_timer = 0

while running:

    dt = min(clock.tick(60) / 1000, 0.05)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if not game_over and not won:

                if event.key == pygame.K_a:
                    left_door = not left_door

                if event.key == pygame.K_d:
                    right_door = not right_door

                if event.key == pygame.K_c:
                    camera = not camera

                if pygame.K_1 <= event.key <= pygame.K_6:

                    camera_room = event.key - pygame.K_1
                    camera = True

            if event.key == pygame.K_r and (game_over or won):

                power = 100
                hour = 12
                night_timer = 0

                left_door = False
                right_door = False

                left_light = False
                right_light = False

                camera = False
                camera_room = 0

                game_over = False
                won = False

                animatronics = {
                    "Freddy": 0,
                    "Bonnie": 0,
                    "Chica": 0,
                    "Foxy": 0
                }

                move_timer = 0

    keys = pygame.key.get_pressed()

    left_light = keys[pygame.K_q]
    right_light = keys[pygame.K_e]

    # ======================================
    # GAME LOGIC
    # ======================================

    if not game_over and not won:

        # Power drain
        power -= usage_level() * dt * 0.12
        power = max(0, power)

        # Animatronic movement
        move_timer += dt

        if move_timer >= 5:

            move_timer = 0

            name = random.choice(
                list(animatronics.keys())
            )

            if animatronics[name] < 4:

                animatronics[name] += 1

        # Bonnie reaches left door
        if animatronics["Bonnie"] >= 4:

            if not left_door:
                game_over = True
            else:
                animatronics["Bonnie"] = 2

        # Chica reaches right door
        if animatronics["Chica"] >= 4:

            if not right_door:
                game_over = True
            else:
                animatronics["Chica"] = 2

        # Foxy approaches left door
        if animatronics["Foxy"] >= 4:

            if not left_door:
                game_over = True
            else:
                animatronics["Foxy"] = 1

        # Freddy approaches right door
        if animatronics["Freddy"] >= 4:

            if not right_door:
                game_over = True
            else:
                animatronics["Freddy"] = 2

        # Power failure
        if power <= 0:

            left_door = False
            right_door = False
            camera = False

        # Night timer
        night_timer += dt

        if night_timer >= 30:

            night_timer = 0
            hour += 1

        if hour >= 18:
            won = True

    # ======================================
    # DRAW GAME
    # ======================================

    if game_over:

        draw_jumpscare()

        draw_text(
            "GAME OVER",
            370, 50, RED, 60
        )

        draw_text(
            "PRESS R TO RESTART",
            380, 620, WHITE, 22
        )

    elif won:

        screen.fill(BLACK)

        draw_text(
            "6 AM",
            400, 220, GREEN, 90
        )

        draw_text(
            "YOU SURVIVED THE NIGHT!",
            270, 350, WHITE, 35
        )

        draw_text(
            "PRESS R TO PLAY AGAIN",
            360, 450, WHITE, 22
        )

    elif camera:

        draw_camera()

    else:

        draw_office()

        # Low power warning
        if power < 20:

            draw_text(
                "LOW POWER!",
                440, 390, RED, 30
            )

        # Controls
        draw_text(
            "A: LEFT DOOR",
            20, 665, WHITE, 15
        )

        draw_text(
            "D: RIGHT DOOR",
            220, 665, WHITE, 15
        )

        draw_text(
            "Q: LEFT LIGHT",
            440, 665, YELLOW, 15
        )

        draw_text(
            "E: RIGHT LIGHT",
            650, 665, YELLOW, 15
        )

        draw_text(
            "C: CAMERAS",
            880, 665, GREEN, 15
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
