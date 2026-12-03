
import pygame
import math
import random
import sys

pygame.init()

WIDTH, HEIGHT = 1100, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hill Racing - Championship")
clock = pygame.time.Clock()

FONT = pygame.font.SysFont("arial", 23, bold=True)
BIG = pygame.font.SysFont("arial", 42, bold=True)

# Colours
WHITE = (255, 255, 255)
BLACK = (25, 25, 30)
GREEN = (75, 170, 75)
DARK_GREEN = (40, 115, 55)
SKY = (110, 190, 245)
GOLD = (255, 205, 35)

FINISH = 5200

# Different cars
CARS = [
    {"name": "Jeep", "colour": (220, 65, 45), "power": 1.0,
     "weight": 1.0, "grip": 1.0, "size": 1.0},
    {"name": "Sports Car", "colour": (40, 120, 245), "power": 1.35,
     "weight": 0.8, "grip": 0.9, "size": 0.85},
    {"name": "Monster Truck", "colour": (235, 165, 30), "power": 1.15,
     "weight": 1.5, "grip": 1.2, "size": 1.35},
    {"name": "Buggy", "colour": (160, 70, 210), "power": 1.2,
     "weight": 0.9, "grip": 1.15, "size": 0.95}
]

selected_car = 0

# Smooth-looking hilly terrain
def ground(x):
    return (
        475
        + 65 * math.sin(x * 0.0025)
        + 34 * math.sin(x * 0.006)
        + 15 * math.sin(x * 0.013)
    )

def slope(x):
    return (ground(x + 2) - ground(x - 2)) / 4

class Car:
    def __init__(self, x, config, player=False, number=0):
        self.x = x
        self.y = ground(x) - 65
        self.vx = 0
        self.vy = 0
        self.angle = 0
        self.angular_velocity = 0
        self.config = config
        self.player = player
        self.number = number
        self.wheel_spin = 0
        self.finished = False

    def update(self, dt, accelerating=False, braking=False, air_left=False,
               air_right=False):

        power = self.config["power"]
        weight = self.config["weight"]
        grip = self.config["grip"]
        size = self.config["size"]

        wheel_distance = 35 * size
        wheel_radius = 16 * size

        # Wheel positions
        dx = math.cos(self.angle) * wheel_distance
        dy = math.sin(self.angle) * wheel_distance

        left_ground = ground(self.x - dx)
        right_ground = ground(self.x + dx)

        left_contact = self.y + dy + wheel_radius >= left_ground
        right_contact = self.y - dy + wheel_radius >= right_ground

        on_ground = left_contact or right_contact

        # Acceleration
        if self.player:
            if accelerating:
                self.vx += 440 * power * dt
            if braking:
                self.vx -= 350 * dt
        else:
            # AI racers maintain speed and react to hills
            target_speed = 255 * power
            if self.x < FINISH:
                self.vx += (target_speed - self.vx) * 0.65 * dt

        # Air control
        if not on_ground:
            if air_left:
                self.angular_velocity -= 3.0 * dt
            if air_right:
                self.angular_velocity += 3.0 * dt

        # Gravity
        self.vy += 850 * dt * weight

        # Terrain suspension
        if on_ground:
            target_angle = math.atan2(
                ground(self.x + 30) - ground(self.x - 30), 60
            )

            angle_difference = (target_angle - self.angle + math.pi) % (
                2 * math.pi
            ) - math.pi

            self.angular_velocity += angle_difference * 11 * dt
            self.angular_velocity *= 0.84

            # Suspension pushes car upwards
            lowest = max(left_ground, right_ground)
            car_bottom = self.y + 30 * size

            if car_bottom > lowest - 3:
                self.vy -= 850 * dt * 1.3
                self.y = min(self.y, lowest - 30 * size)

            # Better grip on the ground
            self.vx *= 1 - 0.25 * dt * (1.3 / grip)

        self.vx *= 0.995
        self.vy = min(self.vy, 950)

        self.x += self.vx * dt
        self.y += self.vy * dt

        self.angle += self.angular_velocity * dt
        self.angle = max(-1.2, min(1.2, self.angle))

        self.wheel_spin += self.vx * dt / max(1, wheel_radius)

        # Keep cars in the race area
        self.x = max(0, self.x)

        if self.x >= FINISH:
            self.finished = True

    def draw(self, surface, camera):
        sx = self.x - camera
        sy = self.y
        size = self.config["size"]

        # Car body shape
        body_points = [
            (-43, -13), (-34, -28), (-13, -34),
            (12, -32), (33, -18), (42, -10),
            (39, 2), (-40, 2)
        ]

        points = []
        for px, py in body_points:
            px *= size
            py *= size

            rx = px * math.cos(self.angle) - py * math.sin(self.angle)
            ry = px * math.sin(self.angle) + py * math.cos(self.angle)

            points.append((sx + rx, sy + ry))

        # Shadow
        pygame.draw.ellipse(
            surface, (70, 80, 70),
            (sx - 45 * size, ground(self.x) - 7,
             90 * size, 12)
        )

        # Body
        pygame.draw.polygon(surface, self.config["colour"], points)
        pygame.draw.polygon(surface, BLACK, points, 2)

        # Windows
        window_points = [
            (-16, -28), (10, -27), (26, -17), (-20, -17)
        ]

        converted = []
        for px, py in window_points:
            px *= size
            py *= size
            rx = px * math.cos(self.angle) - py * math.sin(self.angle)
            ry = px * math.sin(self.angle) + py * math.cos(self.angle)
            converted.append((sx + rx, sy + ry))

        pygame.draw.polygon(surface, (155, 220, 245), converted)

        # Wheels
        for offset in [-30 * size, 30 * size]:
            wx = sx + offset * math.cos(self.angle)
            wy = sy + offset * math.sin(self.angle) + 10 * size

            radius = int(15 * size)

            pygame.draw.circle(surface, BLACK, (int(wx), int(wy)), radius)
            pygame.draw.circle(
                surface, (125, 130, 135),
                (int(wx), int(wy)), max(3, radius // 2)
            )

            # Wheel spokes
            for i in range(4):
                a = self.wheel_spin + i * math.pi / 2
                ex = wx + math.cos(a) * radius * 0.7
                ey = wy + math.sin(a) * radius * 0.7

                pygame.draw.line(
                    surface, WHITE,
                    (int(wx), int(wy)), (int(ex), int(ey)), 2
                )

        # Driver label
        label = "YOU" if self.player else f"RIVAL {self.number}"
        label_surface = pygame.font.SysFont("arial", 15, bold=True).render(
            label, True, BLACK
        )
        surface.blit(label_surface, (sx - 25, sy - 58 * size))


def draw_background(camera):
    screen.fill(SKY)

    # Sun
    pygame.draw.circle(screen, (255, 235, 120), (900, 100), 48)

    # Distant hills
    for layer in range(2):
        points = [(0, HEIGHT)]
        for x in range(0, WIDTH + 20, 20):
            world_x = x + camera * (0.15 + layer * 0.15)
            y = 350 + layer * 55 + 45 * math.sin(world_x * 0.003)
            points.append((x, y))
        points.append((WIDTH, HEIGHT))

        pygame.draw.polygon(
            screen,
            (115 + layer * 25, 180 + layer * 15, 130),
            points
        )

    # Clouds
    for i in range(6):
        x = (i * 250 - camera * 0.2) % (WIDTH + 150)
        pygame.draw.circle(screen, WHITE, (int(x), 100 + i % 3 * 35), 22)
        pygame.draw.circle(screen, WHITE, (int(x + 22), 105 + i % 3 * 35), 25)
        pygame.draw.circle(screen, WHITE, (int(x + 43), 100 + i % 3 * 35), 20)


def draw_terrain(camera):
    points = []
    for sx in range(-10, WIDTH + 20, 8):
        wx = sx + camera
        points.append((sx, ground(wx)))

    polygon = [(0, HEIGHT)] + points + [(WIDTH, HEIGHT)]
    pygame.draw.polygon(screen, GREEN, polygon)

    pygame.draw.lines(screen, DARK_GREEN, False, points, 5)

    # Little grass details
    for sx in range(0, WIDTH, 35):
        wx = sx + camera
        gy = ground(wx)
        pygame.draw.line(
            screen, DARK_GREEN,
            (sx, int(gy)), (sx - 4, int(gy - 7)), 2
        )


# Collectible coins
coins = []
for x in range(300, FINISH, 180):
    coins.append([x, ground(x) - random.randint(65, 110), False])

# Game state
player = None
opponents = []
camera = 0
coin_count = 0
race_started = False
race_over = False
countdown = 3.0
race_time = 0

def new_race():
    global player, opponents, camera, coin_count
    global race_started, race_over, countdown, race_time, coins

    player = Car(100, CARS[selected_car], True)

    opponents = []
    for i in range(4):
        config = random.choice(CARS)
        rival = Car(-100 - i * 110, config, False, i + 1)
        rival.vx = 160 + random.randint(0, 45)
        opponents.append(rival)

    # Put rivals behind the player at the start
    for i, rival in enumerate(opponents):
        rival.x = 100 - (i + 1) * 115
        rival.y = ground(rival.x) - 65

    camera = 0
    coin_count = 0
    race_started = False
    race_over = False
    countdown = 3.0
    race_time = 0

    coins = []
    for x in range(300, FINISH, 180):
        coins.append([x, ground(x) - random.randint(65, 110), False])


new_race()

running = True

while running:
    dt = min(clock.tick(60) / 1000, 0.035)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r:
                new_race()

            if event.key == pygame.K_1 and race_over:
                selected_car = 0
                new_race()
            if event.key == pygame.K_2 and race_over:
                selected_car = 1
                new_race()
            if event.key == pygame.K_3 and race_over:
                selected_car = 2
                new_race()
            if event.key == pygame.K_4 and race_over:
                selected_car = 3
                new_race()

    keys = pygame.key.get_pressed()

    if not race_over:
        if countdown > 0:
            countdown -= dt
        else:
            race_started = True
            race_time += dt

            player.update(
                dt,
                accelerating=keys[pygame.K_RIGHT] or keys[pygame.K_d],
                braking=keys[pygame.K_LEFT] or keys[pygame.K_a],
                air_left=keys[pygame.K_UP] or keys[pygame.K_w],
                air_right=keys[pygame.K_DOWN] or keys[pygame.K_s]
            )

            for rival in opponents:
                rival.update(dt)

            # Collect coins
            for coin in coins:
                if not coin[2]:
                    distance = math.hypot(
                        player.x - coin[0],
                        player.y - coin[1]
                    )
                    if distance < 55:
                        coin[2] = True
                        coin_count += 1

            if player.finished or all(r.finished for r in opponents):
                race_over = True

    # Camera follows player
    camera = max(0, player.x - 300)

    draw_background(camera)
    draw_terrain(camera)

    # Finish line
    finish_x = FINISH - camera
    if -20 < finish_x < WIDTH + 20:
        pygame.draw.line(
            screen, BLACK,
            (int(finish_x), 100),
            (int(finish_x), int(ground(FINISH))),
            5
        )

        for y in range(100, int(ground(FINISH)), 20):
            for x in range(int(finish_x) - 10, int(finish_x) + 10, 10):
                if ((y // 20) + (x // 10)) % 2 == 0:
                    pygame.draw.rect(screen, WHITE, (x, y, 10, 10))

        screen.blit(FONT.render("FINISH", True, BLACK),
                    (finish_x - 40, 75))

    # Coins
    for coin in coins:
        if not coin[2]:
            cx = int(coin[0] - camera)
            cy = int(coin[1])
            if -30 < cx < WIDTH + 30:
                pygame.draw.circle(screen, (180, 130, 15), (cx, cy), 12)
                pygame.draw.circle(screen, GOLD, (cx, cy), 9)
                pygame.draw.circle(screen, WHITE, (cx - 3, cy - 3), 2)

    # Draw opponents first, then player
    for rival in opponents:
        rival.draw(screen, camera)

    player.draw(screen, camera)

    # HUD
    pygame.draw.rect(screen, (255, 255, 255), (15, 15, 290, 110), border_radius=12)
    pygame.draw.rect(screen, BLACK, (15, 15, 290, 110), 2, border_radius=12)

    screen.blit(FONT.render(f"Car: {player.config['name']}", True, BLACK), (30, 25))
    screen.blit(FONT.render(f"Coins: {coin_count}", True, BLACK), (30, 55))
    screen.blit(FONT.render(f"Speed: {int(abs(player.vx))}", True, BLACK), (30, 85))

    # Position
    racers = [player] + opponents
    sorted_racers = sorted(racers, key=lambda c: c.x, reverse=True)
    position = sorted_racers.index(player) + 1

    position_text = BIG.render(
        f"{position}{'st' if position == 1 else 'nd' if position == 2 else 'rd' if position == 3 else 'th'}",
        True, BLACK
    )
    screen.blit(position_text, (WIDTH - 130, 25))
    screen.blit(FONT.render("PLACE", True, BLACK), (WIDTH - 125, 72))

    # Progress bar
    pygame.draw.rect(screen, WHITE, (350, 25, 400, 18), border_radius=8)
    pygame.draw.rect(screen, BLACK, (350, 25, 400, 18), 2, border_radius=8)
    progress = max(0, min(1, player.x / FINISH))
    pygame.draw.rect(
        screen, (40, 180, 70),
        (352, 27, int(396 * progress), 14),
        border_radius=6
    )

    # Countdown
    if countdown > 0:
        number = BIG.render(str(math.ceil(countdown)), True, WHITE)
        screen.blit(number, number.get_rect(center=(WIDTH // 2, 220)))

    # Controls
    controls = FONT.render(
        "D / RIGHT: Accelerate    A / LEFT: Brake    W/S: Air control",
        True, BLACK
    )
    screen.blit(controls, (WIDTH // 2 - controls.get_width() // 2, HEIGHT - 38))

    # End screen
    if race_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 155))
        screen.blit(overlay, (0, 0))

        if player.finished:
            message = "YOU FINISHED!"
        else:
            message = "RACE OVER!"

        title = BIG.render(message, True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 210)))

        result = FONT.render(
            f"Position: {position} / 5     Coins: {coin_count}     Time: {race_time:.1f}s",
            True, WHITE
        )
        screen.blit(result, result.get_rect(center=(WIDTH // 2, 275)))

        screen.blit(
            FONT.render("Press R to race again", True, WHITE),
            (WIDTH // 2 - 100, 340)
        )

        screen.blit(
            FONT.render("1 Jeep   2 Sports Car   3 Monster Truck   4 Buggy",
                        True, WHITE),
            (WIDTH // 2 - 235, 390)
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
