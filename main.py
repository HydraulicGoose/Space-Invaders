import pygame
import random
import data.text as scripts_text

# Init
pygame.init()
screen = pygame.display.set_mode((800, 600))  # Creates the screen

# Title and icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("./data/images/icon.png").convert_alpha()
pygame.display.set_icon(icon)
screen.set_alpha(None)


class Player(pygame.rect.Rect):

    def __init__(self, image, speed, health):
        self.original_pos = [370, 480]
        self.image = image
        self.speed = speed
        self.health = health
        self.momentum = 0
        self.health_timer = 0
        super().__init__(self.original_pos[0], self.original_pos[1], image.get_width(), image.get_height())


class Enemy(pygame.rect.Rect):  # Enemy class

    def __init__(self, image, speed, pos, size, enemy_type, ufo_ending_y=0, hp=1, rotate_timer=0, rotate=1, e_score=1):
        self.image = image
        self.orig_image = image
        self.speed_x = speed[0]
        self.speed_y = speed[1]
        self.pos_x = pos[0]
        self.pos_y = pos[1]
        self.enemy_type = enemy_type
        self.hp = hp
        self.rotate_timer = rotate_timer
        self.rotate = rotate
        self.score = e_score
        self.state = "not ready"
        self.ufo_ending_y = ufo_ending_y
        super().__init__(pos[0], pos[1], size[0], size[1])


class Bullet(pygame.rect.Rect):  # Bullet class

    def __init__(self, image, speed_y, state, pos_x, pos_y, width, height, ):
        self.image = image
        self.speed_y = speed_y
        self.state = state
        super().__init__(pos_x, pos_y, width, height)


# Images
background_image = pygame.transform.scale(pygame.image.load("./data/images/background.png").convert(), (800, 600))
ufo_image = pygame.transform.scale(pygame.image.load("./data/images/ufo.png").convert_alpha(), (64, 64))
small_rock_image = \
    pygame.transform.scale(pygame.image.load("./data/images/small asteroid.png").convert_alpha(), (64, 64))
big_rock_image = pygame.transform.scale(pygame.image.load("./data/images/big asteroid.png").convert_alpha(), (64, 64))
fire_rock_image = pygame.transform.scale(pygame.image.load("./data/images/fire asteroid.png").convert_alpha(), (64, 96))
huge_rock_image = \
    pygame.transform.scale(pygame.image.load("./data/images/huge asteroid.png").convert_alpha(), (128, 128))
ufo_bullet_image = pygame.transform.scale(pygame.image.load("./data/images/enemy bullet.png").convert_alpha(), (64, 64))
boss_ufo_image = pygame.transform.scale(pygame.image.load("./data/images/boss ufo.png").convert_alpha(), (256, 256))
bullet_image = pygame.transform.scale(pygame.image.load("./data/images/bullet.png").convert_alpha(), (64, 64))
heart_image = pygame.transform.scale(pygame.image.load("./data/images/heart.png").convert_alpha(), (32, 32))
gold_heart_image = pygame.transform.scale(pygame.image.load("./data/images/gold heart.png").convert_alpha(), (32, 32))
heart_hud_image = pygame.transform.scale(pygame.image.load("./data/images/heart hud.png").convert_alpha(), (120, 40))
score_hud_image = pygame.transform.scale(pygame.image.load("./data/images/score hud.png").convert_alpha(), (284, 40))
player_image = pygame.transform.scale(pygame.image.load("./data/images/player.png").convert_alpha(), (64, 64))

# Text
hud_font = scripts_text.Font("./data/fonts/large_font.png", (255, 255, 255), (1, 0, 0), 2, )
menu_font = scripts_text.Font("./data/fonts/large_font.png", (255, 255, 255), (1, 0, 0), 3, )
green_score_font = scripts_text.Font("./data/fonts/large_font.png", (0, 255, 0), (1, 0, 0), 1, )
red_score_font = scripts_text.Font("./data/fonts/large_font.png", (255, 0, 0), (1, 0, 0), 1, )

# Player
player = Player(player_image, 12, 3)

# Enemy
enemy_rotate_values = [0.4, 0.6, 0.8, 1]
enemy_timer = 0  # Timer used to spawn enemies
enemy_list = []  # Enemy list
enemy_bullet_timer = -10  # Timer used to shoot enemy bullets
enemy_queue = []  # List used for spawning enemies
enemy_spawn_speed = 200
ufo_timer = 0
render_list = []
ufo_list = []
enemy_bullet_list = [Bullet(ufo_bullet_image, 25, "ready", 0, 0, 50, 19) for i in range(20)]  # Ufo bullets

bullet_list = [Bullet(bullet_image, 25, "ready", 0, 0, 64, 64) for _ in range(10)]  # Bullet

score = 0  # Score

# Colors
white = (255, 255, 255)
black = (0, 0, 0)

# Player bullet timers
bullet_timer_value = 250
bullet_timer = 0


def create_multi_ufo(num_of_ufos, ending_y):
    ending_y_value = 64
    x = 0
    y = -64
    for i in range(num_of_ufos):
        if i % 5 == 0:
            if not i == 0:
                ending_y -= ending_y_value
                y -= ending_y_value
        x += 100
        enemy_list.append(Enemy(ufo_image, (4, 4), (x, y), (48, 48), "ufo", hp=3, ufo_ending_y=ending_y))

        if x % 500 == 0:
            x = 0
    # enemy_queue.extend([Enemy(ufo_image, (random.choice([3, -3]), 3), (random.randint(20, 706), -64), (64, 78), "ufo",
    #                          ufo_ending_y=random.randint(64, 248))for _ in range(40)])


# Tiny rocks
def level1(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_queue.extend([Enemy(small_rock_image, (0, 1), (random.randint(20, 706), -64), (64, 64), "rock",
                               rotate=random.choice(enemy_rotate_values)) for _ in range(5)])
    _enemy_queue.append(Enemy(fire_rock_image, (0, 3), (random.randint(1, 706), -64), (64, 64), "fire rock"))
    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# Big rocks
def level2(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_queue.extend([Enemy(big_rock_image, (0, 1), (random.randint(20, 706), -64), (64, 64), "rock", 3,
                               rotate=random.choice(enemy_rotate_values)) for _ in range(5)])

    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# Rocks, big rocks, fireballs
def level3(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    for i in range(5):
        _enemy_queue.append(Enemy(big_rock_image, (0, 1), (random.randint(20, 706), -64), (64, 64), "rock", 3,
                                  rotate=random.choice(enemy_rotate_values)))

        _enemy_queue.append(Enemy(fire_rock_image, (0, 3), (random.randint(20, 706), -64), (64, 78), "fire rock", ))

        _enemy_queue.append(Enemy(small_rock_image, (0, random.randint(1, 2)), (random.randint(20, 706), -64), (64, 64),
                                  "rock", rotate=random.choice(enemy_rotate_values)))
    random.shuffle(_enemy_queue)
    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# A lot of 3hp big rocks
def level4(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_queue.extend([Enemy(big_rock_image, (0, 1), (random.randint(20, 706), -64), (64, 64), "rock", 3,
                               rotate=random.choice(enemy_rotate_values)) for _ in range(25)])

    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# 10hp huge rocks
def level5(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_queue.extend([Enemy(huge_rock_image, (0, 1), (random.randint(20, 706), -128), (128, 128), "huge rock", 10,
                               rotate=random.choice(enemy_rotate_values)) for _ in range(10)])

    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# A few small and big rocks and a few aliens
def level6(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    for i in range(10):
        _enemy_queue.append(Enemy(small_rock_image, (0, 2), (random.randint(20, 706), -64), (64, 64), "rock",
                                  rotate=random.choice(enemy_rotate_values)))
        _enemy_queue.append(Enemy(big_rock_image, (0, 2), (random.randint(20, 706), -64), (64, 64), "rock", hp=3,
                                  rotate=random.choice(enemy_rotate_values)))
        _enemy_list.append(Enemy(ufo_image, (4, 1), (random.randint(20, 706), -64), (64, 64), "multi ufo", hp=3))

    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# Long asteroid rain with all asteroids
def level7(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    for i in range(15):
        _enemy_queue.append(Enemy(small_rock_image, (0, 2), (random.randint(20, 706), -64), (64, 64), "rock",
                                  rotate=random.choice(enemy_rotate_values)))
        if i > 5:
            _enemy_queue.append(Enemy(big_rock_image, (0, 2), (random.randint(20, 706), -64), (64, 64), "rock", 3,
                                      rotate=random.choice(enemy_rotate_values)))
        if i > 10:
            _enemy_queue.append(Enemy(huge_rock_image, (0, 1), (random.randint(20, 706), -128), (128, 128), "huge rock",
                                      5, rotate=random.choice(enemy_rotate_values)))

    random.shuffle(_enemy_queue)
    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# Fireball storm
def level8(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_queue.extend([Enemy(fire_rock_image, (0, 4), (random.randint(20, 706), -64), (64, 78), "fire rock", )
                         for _ in range(40)])
    _enemy_list.append(_enemy_queue.pop(0))
    return _bullet_timer_value, _enemy_spawn_speed


# A lot of aliens
def level9(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    create_multi_ufo(25, 260)
    return _bullet_timer_value, _enemy_spawn_speed


# Final boss
def level10(_enemy_list, _enemy_queue):
    _bullet_timer_value = 250
    _enemy_spawn_speed = 100

    _enemy_list.append(Enemy(boss_ufo_image, (4, 3), (256, -256), (248, 256), "boss ufo", hp=30))
    return _bullet_timer_value, _enemy_spawn_speed


level = 0  # Level (set to 0) if you wanted level 10 put in level 9
level_list = {1: level1, 2: level2, 3: level3, 4: level4, 5: level5,
              6: level6, 7: level7, 8: level8, 9: level9, 10: level10, }
screen_rect = screen.get_rect()

clock = pygame.time.Clock()  # Clock
game_state = "menu"  # Game state
# Game loop
running = True
while running:
    screen.blit(background_image, (0, 0))  # Clears screen and draws background

    # GAME STATE--------------------------------------------------------------------------------------------------------
    if game_state == "game":  # max score possible 175
    
        for event in pygame.event.get():

            # Stops program when window closes
            if event.type == pygame.QUIT:
                running = False

        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_SPACE]:

            # Shoots bullet
            for bullet in bullet_list:
                if bullet.state == "ready" and bullet_timer <= 0:
                    bullet.state = "shoot"
                    bullet.x = player.x
                    bullet.y = player.y - 8
                    bullet_timer = bullet_timer_value

        player.momentum = 0
        # Stops player when holding down both movement keys
        if pressed[pygame.K_LEFT] and pressed[pygame.K_RIGHT]:
            player.speed = 0
        else:
            player.speed = 12

        # Moves player left or right
        if pressed[pygame.K_LEFT]:
            player.momentum = -player.speed
        elif pressed[pygame.K_RIGHT]:
            player.momentum = player.speed

        player.x += player.momentum
        player.clamp_ip(screen_rect)

        # Bullet movement
        for bullet in bullet_list:
            if bullet_timer > 0:
                bullet_timer -= 1
            elif not bullet.state == "shoot":
                continue

            # Blits bullet
            if bullet.state == "shoot":
                screen.blit(bullet_image, bullet)
                bullet.y -= bullet.speed_y
                if bullet.y <= 0:
                    bullet.y = 480
                    bullet.state = "ready"

                # Bullet collision
                for enemy in enemy_list:
                    if bullet.colliderect(enemy):
                        enemy.hp -= 1
                        bullet.state = "ready"

                        if enemy.hp == 0:
                            score += 1
                            render_list.append([enemy, 30, "green"])
                            enemy_list.remove(enemy)

        # Player health
        if player.health_timer > 2000:
            if player.health < 6:
                player.health += 1
            player.health_timer = 0
        else:
            player.health_timer += 1

        for e in enemy_list:
            # If enemy collides with player kill enemy and hurt player
            if e.colliderect(player):
                if len(enemy_list) > 0:
                    enemy_list.remove(e)
                    player.health -= 1
                    continue

            # Hurts player and kills enemy when enemy reaches bottom
            if e.y >= 523:
                enemy_list.remove(e)
                player.health -= 1
                continue

        for e in enemy_list:
            # Enemy specific behavior
            if e.enemy_type == "rock" or e.enemy_type == "huge rock":
                e.y += e.speed_y
                e.rotate_timer += e.rotate
                e.image = pygame.transform.rotate(e.orig_image, e.rotate_timer)

                # Resets rotation value
                if e.rotate_timer == 360:
                    e.rotate_timer = 0

            elif e.enemy_type == "fire rock":
                e.y += e.speed_y

            elif e.enemy_type == "ufo":
                if e.y < e.ufo_ending_y:
                    e.y += e.speed_y
                    if e.y >= e.ufo_ending_y:
                        e.state = "ready"
                else:
                    e.x += e.speed_x

                    if e.x >= 736:
                        e.speed_x = -e.speed_x
                    elif e.x <= 0:
                        e.speed_x = -e.speed_x
                ufo_list.append(e)

            elif e.enemy_type == "multi ufo":
                if e.y < e.ufo_ending_y:
                    e.y += e.speed_y
                    if e.y >= e.ufo_ending_y:
                        e.state = "ready"
                else:
                    e.x += e.speed_x

                    if e.x >= 736:
                        e.speed_x = -e.speed_x
                    elif e.x <= 0:
                        e.speed_x = -e.speed_x
                ufo_list.append(e)

            elif e.enemy_type == "boss ufo":
                if e.y < 0:
                    e.y += e.speed_y
                else:
                    e.x += e.speed_x

                if e.x < 0:
                    e.speed_x = 4
                elif e.x > 544:
                    e.speed_x = -4

        # Shoots enemy bullets
        if len(ufo_list) > 0:
            if enemy_bullet_timer > 50 - len(ufo_list):
                shuffled_ufo_list = random.sample(ufo_list, len(ufo_list))
                for e in shuffled_ufo_list:
                    if e.state == "ready":
                        for _bullet in enemy_bullet_list:
                            if _bullet.state == "ready":
                                _bullet.state = "shoot"
                                _bullet.x, _bullet.y = e.x + 7, e.y + 55
                                enemy_bullet_timer = 0
                                break
                        else:
                            continue  # only executed if the inner loop did NOT break
                        break  # only executed if the inner loop DID break
            else:
                enemy_bullet_timer += 1

        for enemy_bullet in enemy_bullet_list:

            # Kills bullet and hurts player
            if enemy_bullet.colliderect(player):
                enemy_bullet.state = "ready"
                enemy_bullet.y = -64
                player.health -= 1

            # Kills bullet if bullet goes out of bounds
            elif enemy_bullet.y >= 600:
                enemy_bullet.state = "ready"

            # If bullet is fired move bullet
            if enemy_bullet.state == "shoot":
                enemy_bullet.y += 5
                continue
        ufo_list = []

        # Kills player and resets game
        if player.health < 1:
            game_state = "menu"#boss ufo needs to be reworked
            player = Player(player_image, 12, 3)#add score values for each enemy type
            enemy_timer = 0#create spritesheet system
            enemy_list = []#change text from [(), ...] to ()
            enemy_bullet_timer = -10#create spritesheet maker
            enemy_bullet_list = []
            enemy_queue = []
            enemy_spawn_speed = 0
            bullet_timer_value = 250
            bullet_timer = 0
            level = 1
            score = 0

        # Level
        if level >= 11:
            game_state = "win"
        elif len(enemy_list) == 0 and len(enemy_queue) == 0:
            level += 1
            try:
                enemy_spawn_speed, bullet_timer_value = level_list[level](enemy_list, enemy_queue)
            except Exception:
                pass

        # Spawns enemies if there arent enough enemies on screen and if enemy timer went off
        if enemy_timer >= enemy_spawn_speed:
            if len(enemy_queue) > 0:
                enemy_list.append(enemy_queue.pop(0))
                enemy_timer = 0
        else:
            enemy_timer += 1

        # SECTION FOR BLITTING AND UPDATING SCREEN

        # Blits enemies
        for enemy in enemy_list:
            screen.blit(enemy.image, (enemy.centerx - int(enemy.image.get_width() / 2),
                                      enemy.centery - int(enemy.image.get_height() / 2)))
        for bullet in enemy_bullet_list:
            if bullet.state == "shoot":
                screen.blit(bullet.image, (bullet.centerx - int(bullet.image.get_width() / 2),
                                           bullet.centery - int(bullet.image.get_height() / 2)))

        screen.blit(player_image, player)  # Blits player

        screen.blit(heart_hud_image, (0, 560))
        screen.blit(score_hud_image, (516, 560))

        # Blits health
        if player.health >= 4:
            screen.blit(gold_heart_image, (4, 564))
        else:
            screen.blit(heart_image, (4, 564))
        if player.health >= 5:
            screen.blit(gold_heart_image, (44, 564))
        elif player.health >= 2:
            screen.blit(heart_image, (44, 564))
        if player.health >= 6:
            screen.blit(gold_heart_image, (84, 564))
        elif player.health >= 3:
            screen.blit(heart_image, (84, 564))

        hud_font.render("Score: " + str(score), screen, [(524, 568)])
        hud_font.render("Level: " + str(level), screen, [(674, 568)])

        for render in render_list:
            if render[2] == "green":
                green_score_font.render("+ " + str(render[0].score), screen,
                                        [((render[0].x + render[0].width / 2) -
                                          (green_score_font.width("+ " + str(render[0].score))[-1] / 2),
                                          (render[0].y + render[0].height / 2) -
                                          (green_score_font.height("+ " + str(render[0].score)) / 2))])
                render[1] -= 1
                if render[1] <= 0:
                    render_list.remove(render)
            elif render[2] == "red":
                red_score_font.render("- " + str(render[0].score), screen,
                                      [((render[0].x + render[0].width / 2) -
                                        (green_score_font.width("+ " + str(render[0].score))[-1] / 2),
                                        (render[0].y + render[0].height / 2) -
                                        (green_score_font.height("+ " + str(render[0].score)) / 2))])

        
        pygame.display.update()

    # MENU STATE--------------------------------------------------------------------------------------------------------
    elif game_state == "menu":

        # Stops program when window closes
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Starts game when player presses a key
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                game_state = "game"

        menu_font.render("PRESS ANY KEY TO START", screen,
                         [(screen.get_width() / 2 - menu_font.width("PRESS ANY KEY TO START")[-1] / 2,
                           screen.get_height() / 2 - menu_font.height("PRESS ANY KEY TO START") / 2)])

        pygame.display.flip()  # Updates screen

    # WIN STATE---------------------------------------------------------------------------------------------------------
    elif game_state == "win":
        # Stops program when window closes
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        y_pos = screen.get_height() / 2 - menu_font.height("YOU WON!") / 2
        menu_font.render("YOU WON!\nSCORE: " + str(score), screen,
                         [(400 - (menu_font.width("YOU WON!")[-1] / 2), y_pos),
                          (400 - (menu_font.width(("SCORE: " + str(score)))[-1] / 2), y_pos)])

        pygame.display.flip()  # Updates screen
    clock.tick(60)
