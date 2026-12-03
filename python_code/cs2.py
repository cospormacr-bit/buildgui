
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math

app = Ursina()

window.title = "NEON STRIKE 3D"
window.borderless = False
window.fullscreen = False
window.exit_button.visible = False
window.fps_counter.enabled = True
window.color = color.rgb(18, 23, 38)

# --------------------------------------------------
# LIGHTING
# --------------------------------------------------

AmbientLight(color=color.rgba(130, 130, 130, 255))

sun = DirectionalLight()
sun.color = color.rgb(255, 235, 210)
sun.look_at(Vec3(1, -2, -1))

# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

BOT_COUNT = 8
PLAYER_SPEED = 7
PLAYER_HEALTH = 100

game_state = "menu"
player_health = 100
score = 0
round_time = 180

selected_map = 0
character_skin = 0
blaster_skin = 0
difficulty = 1

bots = []
projectiles = []
world = Entity()

player = None
weapon = None

# --------------------------------------------------
# COLOURS
# --------------------------------------------------

SKINS = [
    color.rgb(30, 110, 230),
    color.rgb(230, 45, 45),
    color.rgb(35, 180, 85),
    color.rgb(150, 65, 210),
    color.rgb(235, 145, 25)
]

BLASTER_SKINS = [
    color.rgb(0, 180, 255),
    color.rgb(255, 50, 150),
    color.rgb(80, 255, 100),
    color.rgb(255, 160, 20),
    color.rgb(170, 100, 255)
]

MAPS = [
    {
        "name": "NEON CITY",
        "floor": color.rgb(35, 40, 55),
        "wall": color.rgb(75, 85, 105),
        "accent": color.rgb(0, 180, 255)
    },
    {
        "name": "DESERT BASE",
        "floor": color.rgb(105, 75, 45),
        "wall": color.rgb(160, 120, 75),
        "accent": color.rgb(255, 145, 25)
    },
    {
        "name": "SPACE STATION",
        "floor": color.rgb(25, 25, 45),
        "wall": color.rgb(65, 65, 100),
        "accent": color.rgb(200, 60, 255)
    }
]

# --------------------------------------------------
# UI
# --------------------------------------------------

menu = Entity(parent=camera.ui)

Text(
    "NEON STRIKE",
    parent=menu,
    y=.36,
    scale=3,
    origin=(0, 0),
    color=color.rgb(0, 200, 255)
)

Text(
    "3D ARENA CHALLENGE",
    parent=menu,
    y=.24,
    scale=1,
    origin=(0, 0),
    color=color.white
)

def make_button(text, y, action):
    return Button(
        text=text,
        parent=menu,
        y=y,
        scale=(.32, .065),
        color=color.rgb(35, 50, 75),
        highlight_color=color.rgb(0, 160, 220),
        text_color=color.white,
        on_click=action
    )

# --------------------------------------------------
# WORLD
# --------------------------------------------------

def clear_world():
    global bots, projectiles

    for entity in list(world.children):
        destroy(entity)

    bots.clear()
    projectiles.clear()

def build_map():
    settings = MAPS[selected_map]

    # Floor
    Entity(
        parent=world,
        model="cube",
        position=(0, -.5, 0),
        scale=(50, 1, 50),
        color=settings["floor"],
        collider="box"
    )

    # Outer walls
    wall_data = [
        ((0, 3, 25), (50, 6, 1)),
        ((0, 3, -25), (50, 6, 1)),
        ((25, 3, 0), (1, 6, 50)),
        ((-25, 3, 0), (1, 6, 50))
    ]

    for pos, size in wall_data:
        Entity(
            parent=world,
            model="cube",
            position=pos,
            scale=size,
            color=settings["wall"],
            collider="box"
        )

    # Arena cover
    positions = [
        (-10, 2, -8), (10, 2, -8),
        (-10, 2, 8), (10, 2, 8),
        (0, 2, 13), (0, 2, -13),
        (-17, 2, 0), (17, 2, 0)
    ]

    for pos in positions:
        Entity(
            parent=world,
            model="cube",
            position=pos,
            scale=(3, 4, 3),
            color=settings["wall"],
            collider="box"
        )

        Entity(
            parent=world,
            model="cube",
            position=(pos[0], 4.05, pos[2]),
            scale=(3.1, .12, 3.1),
            color=settings["accent"]
        )

    # Floor markings
    for x in range(-20, 21, 5):
        Entity(
            parent=world,
            model="cube",
            position=(x, .02, 0),
            scale=(.04, .03, 45),
            color=color.rgb(65, 75, 95)
        )

    # Decorative ceiling lights
    for x in range(-20, 21, 10):
        for z in [-22, 22]:
            Entity(
                parent=world,
                model="cube",
                position=(x, 5, z),
                scale=(2, .25, .3),
                color=settings["accent"]
            )

    # Dark sky
    Entity(
        parent=world,
        model="sphere",
        scale=100,
        color=color.rgb(18, 23, 38),
        double_sided=True
    )

# --------------------------------------------------
# PLAYER WEAPON
# --------------------------------------------------

def create_weapon():
    global weapon

    weapon = Entity(
        parent=camera,
        model="cube",
        position=(.55, -.42, .9),
        scale=(.25, .22, .85),
        color=BLASTER_SKINS[blaster_skin]
    )

    Entity(
        parent=weapon,
        model="cube",
        position=(0, .15, .15),
        scale=(.7, .3, .4),
        color=color.rgb(45, 50, 65)
    )

    Entity(
        parent=weapon,
        model="sphere",
        position=(0, 0, -.48),
        scale=.18,
        color=BLASTER_SKINS[blaster_skin]
    )

# --------------------------------------------------
# BOTS
# --------------------------------------------------

class Bot(Entity):

    def __init__(self, position):
        super().__init__(
            parent=world,
            position=position,
            model="cube",
            scale=(.8, 1.5, .6),
            color=random.choice(SKINS),
            collider="box"
        )

        self.health = 100
        self.speed = random.uniform(1.8, 2.8) * difficulty
        self.attack_timer = random.uniform(1, 3)
        self.alive = True
        self.wobble = random.random() * 10

        self.head = Entity(
            parent=self,
            model="sphere",
            y=.68,
            scale=.55,
            color=color.rgb(220, 190, 155)
        )

        self.eye = Entity(
            parent=self.head,
            model="sphere",
            position=(0, 0, -.48),
            scale=.18,
            color=color.rgb(255, 50, 50)
        )

        self.label = Text(
            parent=self,
            text="BOT",
            y=1.2,
            scale=5,
            billboard=True,
            color=color.rgb(255, 70, 70)
        )

    def update(self):
        if not self.alive or game_state != "playing":
            return

        if player is None:
            return

        distance_to_player = distance_xz(
            self.position,
            player.position
        )

        if distance_to_player > 2:
            direction = Vec3(
                player.x - self.x,
                0,
                player.z - self.z
            ).normalized()

            side = Vec3(-direction.z, 0, direction.x)

            self.position += (
                direction * self.speed * time.dt
                + side * math.sin(
                    time.time() * 2 + self.wobble
                ) * .6 * time.dt
            )

        self.look_at_2d(player.position, "y")

        self.attack_timer -= time.dt

        if self.attack_timer <= 0 and distance_to_player < 28:
            self.attack_timer = random.uniform(
                2, 3.5
            ) / difficulty

            create_projectile(
                self.position + Vec3(0, .5, 0),
                player.position + Vec3(0, 1, 0),
                False
            )

    def hit(self):
        global score

        if not self.alive:
            return

        self.health -= 25
        self.color = color.rgb(255, 220, 80)

        invoke(
            setattr,
            self,
            "color",
            SKINS[0],
            delay=.12
        )

        if self.health <= 0:
            self.alive = False

            if self in bots:
                bots.remove(self)

            destroy(self)

            score += 100
            score_text.text = "SCORE: " + str(score)

            invoke(spawn_bot, delay=3)

# --------------------------------------------------
# PROJECTILES
# --------------------------------------------------

def create_projectile(start, target, friendly):
    direction = (target - start).normalized()

    orb = Entity(
        parent=world,
        model="sphere",
        position=start,
        scale=.25 if friendly else .3,
        color=(
            BLASTER_SKINS[blaster_skin]
            if friendly
            else color.rgb(255, 40, 40)
        )
    )

    orb.direction = direction
    orb.speed = 24 if friendly else 12
    orb.life = 3
    orb.friendly = friendly

    projectiles.append(orb)

def update_projectiles():
    global player_health

    for orb in list(projectiles):
        orb.position += orb.direction * orb.speed * time.dt
        orb.life -= time.dt

        if orb.life <= 0:
            projectiles.remove(orb)
            destroy(orb)
            continue

        if orb.friendly:
            for bot in list(bots):
                if distance(
                    orb.position,
                    bot.position + Vec3(0, .5, 0)
                ) < 1:

                    bot.hit()

                    if orb in projectiles:
                        projectiles.remove(orb)

                    destroy(orb)
                    break

        else:
            if distance(
                orb.position,
                player.position + Vec3(0, 1, 0)
            ) < 1:

                player_health -= 10

                health_text.text = (
                    "ENERGY: " + str(max(0, player_health))
                )

                if orb in projectiles:
                    projectiles.remove(orb)

                destroy(orb)

                if player_health <= 0:
                    end_game()

# --------------------------------------------------
# BOT SPAWNING
# --------------------------------------------------

def spawn_bot():
    if game_state != "playing":
        return

    if len(bots) >= BOT_COUNT:
        return

    x = random.choice([-18, -12, 12, 18])
    z = random.choice([-18, -12, 12, 18])

    bot = Bot(position=(x, 1, z))
    bots.append(bot)

def spawn_all_bots():
    for i in range(BOT_COUNT):
        spawn_bot()

# --------------------------------------------------
# CUSTOMISATION
# --------------------------------------------------

def next_character():
    global character_skin

    character_skin = (
        character_skin + 1
    ) % len(SKINS)

    character_text.text = (
        "CHARACTER: " + str(character_skin + 1)
    )

def next_blaster():
    global blaster_skin

    blaster_skin = (
        blaster_skin + 1
    ) % len(BLASTER_SKINS)

    blaster_text.text = (
        "BLASTER: " + str(blaster_skin + 1)
    )

def next_map():
    global selected_map

    selected_map = (
        selected_map + 1
    ) % len(MAPS)

    map_text.text = "MAP: " + MAPS[selected_map]["name"]

def change_difficulty():
    global difficulty

    difficulty = difficulty % 3 + 1

    difficulty_text.text = [
        "DIFFICULTY: EASY",
        "DIFFICULTY: MEDIUM",
        "DIFFICULTY: HARD"
    ][difficulty - 1]

# --------------------------------------------------
# GAME FLOW
# --------------------------------------------------

def start_game():
    global player, player_health, score
    global round_time, game_state, weapon

    menu.enabled = False
    clear_world()

    player_health = 100
    score = 0
    round_time = 180
    game_state = "playing"

    build_map()

    player = FirstPersonController(
        position=(0, 2, 0),
        speed=PLAYER_SPEED,
        jump_height=2,
        gravity=1
    )

    player.cursor.visible = False
    mouse.locked = True

    create_weapon()
    spawn_all_bots()

    health_text.text = "ENERGY: 100"
    score_text.text = "SCORE: 0"

    hud.enabled = True
    end_panel.enabled = False

def end_game():
    global game_state

    if game_state != "playing":
        return

    game_state = "over"
    mouse.locked = False

    end_panel.enabled = True
    end_title.text = "ROUND COMPLETE"
    end_score.text = "FINAL SCORE: " + str(score)

def return_menu():
    global game_state, player, weapon

    game_state = "menu"
    mouse.locked = False

    clear_world()

    if player:
        destroy(player)
        player = None

    weapon = None

    menu.enabled = True
    hud.enabled = False
    end_panel.enabled = False

# --------------------------------------------------
# MENU
# --------------------------------------------------

make_button("PLAY", .08, start_game)
make_button("CUSTOMISE CHARACTER", -.02, next_character)
make_button("CUSTOMISE BLASTER", -.12, next_blaster)
make_button("CHANGE MAP", -.22, next_map)
make_button("DIFFICULTY", -.32, change_difficulty)

character_text = Text(
    parent=menu,
    text="CHARACTER: 1",
    y=-.47,
    x=-.35,
    scale=1.2,
    color=color.white
)

blaster_text = Text(
    parent=menu,
    text="BLASTER: 1",
    y=-.53,
    x=-.35,
    scale=1.2,
    color=color.white
)

map_text = Text(
    parent=menu,
    text="MAP: NEON CITY",
    y=-.59,
    x=-.35,
    scale=1.2,
    color=color.white
)

difficulty_text = Text(
    parent=menu,
    text="DIFFICULTY: EASY",
    y=-.65,
    x=-.35,
    scale=1.2,
    color=color.white
)

# --------------------------------------------------
# HUD
# --------------------------------------------------

hud = Entity(parent=camera.ui, enabled=False)

health_text = Text(
    parent=hud,
    text="ENERGY: 100",
    position=(-.85, .45),
    scale=1.5,
    color=color.rgb(50, 255, 100)
)

score_text = Text(
    parent=hud,
    text="SCORE: 0",
    position=(-.85, .38),
    scale=1.3,
    color=color.white
)

bot_text = Text(
    parent=hud,
    text="BOTS: 8",
    position=(.65, .45),
    scale=1.3,
    color=color.rgb(255, 80, 80)
)

timer_text = Text(
    parent=hud,
    text="TIME: 180",
    position=(.65, .39),
    scale=1.3,
    color=color.rgb(255, 210, 50)
)

crosshair = Text(
    parent=hud,
    text="+",
    origin=(0, 0),
    scale=2,
    color=color.rgb(255, 220, 50)
)

# --------------------------------------------------
# END SCREEN
# --------------------------------------------------

end_panel = Entity(parent=camera.ui, enabled=False)

end_title = Text(
    parent=end_panel,
    text="ROUND COMPLETE",
    origin=(0, 0),
    y=.2,
    scale=2.5,
    color=color.white
)

end_score = Text(
    parent=end_panel,
    text="FINAL SCORE: 0",
    origin=(0, 0),
    y=.05,
    scale=1.5,
    color=color.yellow
)

Button(
    parent=end_panel,
    text="MAIN MENU",
    y=-.15,
    scale=(.3, .07),
    color=color.rgb(35, 50, 75),
    highlight_color=color.cyan,
    on_click=return_menu
)

# --------------------------------------------------
# INPUT
# --------------------------------------------------

def input(key):
    if game_state != "playing":
        return

    if key == "left mouse down":
        start = camera.world_position + camera.forward * 1.2
        target = start + camera.forward * 35

        create_projectile(start, target, True)

    if key == "escape":
        return_menu()

# --------------------------------------------------
# MAIN UPDATE
# --------------------------------------------------

def update():
    global round_time

    if game_state != "playing":
        return

    round_time -= time.dt

    if round_time <= 0:
        round_time = 0
        end_game()
        return

    timer_text.text = "TIME: " + str(int(round_time))
    bot_text.text = "BOTS: " + str(len(bots))

    for bot in list(bots):
        bot.update()

    update_projectiles()

    if weapon:
        weapon.position = Vec3(
            .55 + math.sin(time.time() * 8) * .008,
            -.42 + abs(math.sin(time.time() * 8)) * .008,
            .9
        )

    if player:
        player.x = max(-23, min(23, player.x))
        player.z = max(-23, min(23, player.z))

# --------------------------------------------------
# RUN GAME
# --------------------------------------------------

app.run()
