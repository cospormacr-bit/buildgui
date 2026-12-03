import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 500

score = 0
game_over = False

bee = Actor("bee")
bee.pos = 100, 100

# Create multiple flowers
flowers = []

for i in range(5):
    flower = Actor("flower")
    flower.pos = randint(70, WIDTH - 70), randint(70, HEIGHT - 70)
    flowers.append(flower)


def draw():
    screen.blit("background", (0, 0))

    # Draw all the flowers
    for flower in flowers:
        flower.draw()

    bee.draw()

    screen.draw.text(
        "Score " + str(score),
        color="orange",
        topleft=(10, 10)
    )

    if game_over:
        screen.fill("grey")
        screen.draw.text(
            "Time's Up! Your Final Score: " + str(score),
            midtop=(WIDTH / 2, 10),
            fontsize=40,
            color="red"
        )


def place_flower(flower):
    flower.x = randint(70, WIDTH - 70)
    flower.y = randint(70, HEIGHT - 70)


def time_up():
    global game_over
    game_over = True


def update():
    global score

    if keyboard.left:
        bee.x = bee.x - 2

    if keyboard.right:
        bee.x = bee.x + 2

    if keyboard.up:
        bee.y = bee.y - 2

    if keyboard.down:
        bee.y = bee.y + 2

    # Check every flower for collisions
    for flower in flowers:
        if bee.colliderect(flower):
            score = score + 10
            place_flower(flower)


clock.schedule(time_up, 60.0)

pgzrun.go()