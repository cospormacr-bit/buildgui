
from ursina import *
from ursina.prefabs import *
import random
import math

app = Ursina()

window.title = "Battle Royale 3D"
window.borderless = False
window.fullscreen = False
window.exit_button.visible = True
window.fps_counter.enabled = True

# -------------------------
# GAME SETTINGS
# -------------------------

health = 100
ammo = 30
reserve_ammo = 120
wood = 100
kills = 0
storm_radius = 65
storm_timer = 0
game_over = False
shoot_cooldown = 0

# -------------------------
# WORLD
# -------------------------

Sky(color=color.rgb(110, 180, 230))

ground = Entity(
    model='plane',
    scale=200,
    texture='white_cube',
    texture_scale=(100, 100),
    color=color.rgb(75, 145, 65),
    collider='box'
)

# Random trees
for i in range(100):
    x = random.randint(-80, 80)
    z = random.randint(-80, 80)

    if abs(x) < 8 and abs(z) < 8:
        continue

    Entity(
        model='cylinder',
        position=(x, 2, z),
        scale=(1, 5, 1),
        color=color.rgb(110, 70, 35),
        collider='box'
    )

    Entity(
        model='sphere',
        position=(x, 5, z),
        scale=4,
        color=color.rgb(35, 120, 45)
    )

# -------------------------
# PLAYER
# -------------------------

player = Entity(
    model='cube',
    color=color.azure,
    scale=(1, 2, 1),
    position=(0, 1, 0),
    collider='box'
)

player_speed = 9
jump_velocity = 0
grounded = True

camera.position = (0, 12, -18)
camera.fov = 90

mouse.locked = True

# Weapon model
gun = Entity(
    parent=camera,
    model='cube',
    color=color.dark_gray,
    position=(0.65, -0.5, 1.2),
    scale=(0.18, 0.18, 0.8)
)

# -------------------------
# ENEMY BOTS
# -------------------------

bots = []

def spawn_bot():
    x = random.randint(-45, 45)
    z = random.randint(-45, 45)

    if abs(x) < 10 and abs(z) < 10:
        x += 15

    bot = Entity(
        model='cube',
        color=color.red,
        position=(x, 1, z),
        scale=(1, 2, 1),
        collider='box'
    )

    bot.health = 100
    bot.attack_timer = 0
    bot.move_speed = random.uniform(2, 3.5)

    bots.append(bot)


for i in range(12):
    spawn_bot()

# -------------------------
# BUILDING
# -------------------------

buildings = []

def build_wall():
    global wood

    if wood < 10:
        return

    wood -= 10

    direction = Vec3(
        player.forward.x, 0, player.forward.z
    ).normalized()

    pos = player.position + direction * 4
    pos = Vec3(round(pos.x / 2) * 2, 2, round(pos.z / 2) * 2)

    wall = Entity(
        model='cube',
        position=pos,
        scale=(4, 4, 0.3),
        color=color.rgb(160, 105, 60),
        collider='box'
    )

    buildings.append(wall)


def build_ramp():
    global wood

    if wood < 15:
        return

    wood -= 15

    direction = Vec3(
        player.forward.x, 0, player.forward.z
    ).normalized()

    pos = player.position + direction * 4

    ramp = Entity(
        model='cube',
        position=(pos.x, 1, pos.z),
        rotation_x=-25,
        scale=(4, 0.3, 5),
        color=color.rgb(160, 105, 60),
        collider='box'
    )

    buildings.append(ramp)

# -------------------------
# LOOT
# -------------------------

loot = []

def spawn_loot():
    x = random.randint(-40, 40)
    z = random.randint(-40, 40)

    item_type = random.choice(['health', 'ammo', 'wood'])

    if item_type == 'health':
        item_color = color.lime
    elif item_type == 'ammo':
        item_color = color.yellow
    else:
        item_color = color.orange

    item = Entity(
        model='cube',
        position=(x, 0.7, z),
        scale=0.8,
        color=item_color,
        collider='box'
    )

    item.item_type = item_type
    loot.append(item)


for i in range(20):
    spawn_loot()

# -------------------------
# SHOOTING
# -------------------------

def shoot():
    global ammo, shoot_cooldown, kills

    if game_over or shoot_cooldown > 0:
        return

    if ammo <= 0:
        return

    ammo -= 1
    shoot_cooldown = 0.2

    hit = raycast(
        camera.world_position,
        camera.forward,
        distance=100,
        ignore=[player]
    )

    if hit.hit and hit.entity in bots:
        bot = hit.entity
        bot.health -= 35

        if bot.health <= 0:
            bots.remove(bot)
            destroy(bot)
            kills += 1

# -------------------------
# RELOADING
# -------------------------

def reload():
    global ammo, reserve_ammo

    if ammo == 30 or reserve_ammo <= 0:
        return

    needed = 30 - ammo
    amount = min(needed, reserve_ammo)

    ammo += amount
    reserve_ammo -= amount

# -------------------------
# GAME UI
# -------------------------

health_text = Text(
    text='HEALTH: 100',
    position=(-0.85, 0.45),
    scale=1.5,
    color=color.lime
)

ammo_text = Text(
    text='AMMO: 30 / 120',
    position=(-0.85, 0.39),
    scale=1.5
)

wood_text = Text(
    text='WOOD: 100',
    position=(-0.85, 0.33),
    scale=1.5,
    color=color.orange
)

kills_text = Text(
    text='ELIMINATIONS: 0',
    position=(-0.85, 0.27),
    scale=1.5
)

bots_text = Text(
    text='ENEMIES: 12',
    position=(0.55, 0.45),
    scale=1.5
)

storm_text = Text(
    text='STORM: 65',
    position=(0.55, 0.39),
    scale=1.5,
    color=color.azure
)

message = Text(
    text='',
    origin=(0, 0),
    scale=3,
    background=True
)

crosshair = Text(
    text='+',
    origin=(0, 0),
    scale=2,
    color=color.white
)

# -------------------------
# PLAYER MOVEMENT
# -------------------------

def update():
    global health, wood, storm_radius
    global storm_timer, jump_velocity, grounded
    global shoot_cooldown, game_over

    if game_over:
        return

    dt = time.dt

    shoot_cooldown = max(0, shoot_cooldown - dt)

    # Camera direction
    camera_direction = Vec3(
        camera.forward.x, 0, camera.forward.z
    ).normalized()

    right_direction = Vec3(
        camera.right.x, 0, camera.right.z
    ).normalized()

    movement = Vec3(0, 0, 0)

    if held_keys['w']:
        movement += camera_direction

    if held_keys['s']:
        movement -= camera_direction

    if held_keys['d']:
        movement += right_direction

    if held_keys['a']:
        movement -= right_direction

    if movement.length() > 0:
        movement = movement.normalized()
        player.position += movement * player_speed * dt

        player.rotation_y = math.degrees(
            math.atan2(movement.x, movement.z)
        )

    # Jumping and gravity
    jump_velocity -= 25 * dt
    player.y += jump_velocity * dt

    if player.y <= 1:
        player.y = 1
        jump_velocity = 0
        grounded = True

    # Keep player inside the map
    player.x = clamp(player.x, -95, 95)
    player.z = clamp(player.z, -95, 95)

    # Third-person camera
    target_camera = player.position + Vec3(0, 10, -15)

    camera.position = lerp(
        camera.position,
        target_camera,
        5 * dt
    )

    camera.look_at(player.position + Vec3(0, 1, 0))

    # ---------------------
    # BOT AI
    # ---------------------

    for bot in bots[:]:
        direction = player.position - bot.position
        direction.y = 0

        distance = direction.length()

        if distance > 2:
            direction = direction.normalized()

            bot.position += (
                direction * bot.move_speed * dt
            )

            bot.rotation_y = math.degrees(
                math.atan2(direction.x, direction.z)
            )

        bot.attack_timer -= dt

        if distance < 3 and bot.attack_timer <= 0:
            health -= 8
            bot.attack_timer = 1.2

    # ---------------------
    # LOOT COLLECTION
    # ---------------------

    for item in loot[:]:
        item.rotation_y += 80 * dt

        distance = (
            player.position - item.position
        ).length()

        if distance < 2.5:
            if item.item_type == 'health':
                health = min(100, health + 25)

            elif item.item_type == 'ammo':
                reserve_ammo += 30

            elif item.item_type == 'wood':
                wood += 30

            loot.remove(item)
            destroy(item)

    # ---------------------
    # STORM
    # ---------------------

    storm_timer += dt

    if storm_timer >= 20:
        storm_timer = 0
        storm_radius = max(8, storm_radius - 8)

    distance_from_center = math.sqrt(
        player.x ** 2 + player.z ** 2
    )

    if distance_from_center > storm_radius:
        health -= 5 * dt

    # ---------------------
    # UI UPDATES
    # ---------------------

    health_text.text = f'HEALTH: {max(0, int(health))}'
    ammo_text.text = f'AMMO: {ammo} / {reserve_ammo}'
    wood_text.text = f'WOOD: {wood}'
    kills_text.text = f'ELIMINATIONS: {kills}'
    bots_text.text = f'ENEMIES: {len(bots)}'
    storm_text.text = f'STORM: {storm_radius}'

    if health <= 0:
        health = 0
        end_game(False)

    if len(bots) == 0:
        end_game(True)

# -------------------------
# GAME END
# -------------------------

def end_game(won):
    global game_over

    game_over = True
    mouse.locked = False

    if won:
        message.text = 'VICTORY ROYALE!'
        message.color = color.yellow
    else:
        message.text = 'GAME OVER'
        message.color = color.red

# -------------------------
# CONTROLS
# -------------------------

def input(key):
    global jump_velocity, grounded

    if game_over:
        if key == 'escape':
            application.quit()
        return

    if key == 'left mouse down':
        shoot()

    if key == 'r':
        reload()

    if key == 'q':
        build_wall()

    if key == 'e':
        build_ramp()

    if key == 'space' and grounded:
        jump_velocity = 10
        grounded = False

    if key == 'escape':
        mouse.locked = not mouse.locked

# -------------------------
# START GAME
# -------------------------

message.text = ''

print("BATTLE ROYALE STARTED!")
print("WASD = Move")
print("SPACE = Jump")
print("LEFT CLICK = Shoot")
print("R = Reload")
print("Q = Build Wall")
print("E = Build Ramp")
print("ESC = Unlock Mouse")

app.run()
