
import pygame
import random
import math

# Initialize pygame
pygame.init()

# ---------------- GAME SETTINGS ----------------

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cosmic Worm - The Planet Eater")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (10, 8, 25)
PURPLE = (170, 100, 255)
PLANET_COLORS = [
    (255, 100, 120),
    (100, 180, 255),
    (255, 200, 80),
    (130, 230, 160),
    (200, 130, 255)
]

# Fonts
font = pygame.font.SysFont("Arial", 25, bold=True)
big_font = pygame.font.SysFont("Arial", 55, bold=True)

# ---------------- WORM SETTINGS ----------------

# The worm starts at the center of the screen
worm = [(400, 300), (380, 300), (360, 300)]

worm_radius = 12
worm_speed = 2

# Starting movement direction
direction = (1, 0)

# ---------------- PLANET SETTINGS ----------------

def create_planet():
    # Generate a planet at a random position
    x = random.randint(30, WIDTH - 30)
    y = random.randint(30, HEIGHT - 30)

    color = random.choice(PLANET_COLORS)
    radius = random.randint(10, 20)

    return {
        "x": x,
        "y": y,
        "color": color,
        "radius": radius
    }

planet = create_planet()

# ---------------- ASTEROID SETTINGS ----------------

def create_asteroid():
    # Random position and movement for asteroid
    return {
        "x": random.randint(40, WIDTH - 40),
        "y": random.randint(40, HEIGHT - 40),
        "speed_x": random.choice([-2, -1, 1, 2]),
        "speed_y": random.choice([-2, -1, 1, 2]),
        "radius": 15
    }

asteroids = [create_asteroid() for _ in range(4)]

# ---------------- BACKGROUND STARS ----------------

stars = []

for i in range(800):
    stars.append((
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT)
    ))

# ---------------- GAME VARIABLES ----------------

score = 0
game_over = False
running = True

# ---------------- MAIN GAME LOOP ----------------



# ---------------- MAIN GAME LOOP ----------------

while running:

    clock.tick(60)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Restart game
            if game_over and event.key == pygame.K_r:
                worm = [(400, 300), (380, 300), (360, 300)]
                direction = (1, 0)
                score = 0
                planet = create_planet()
                asteroids = [create_asteroid() for _ in range(3)]
                game_over = False

    # ---------------- GAME LOGIC ----------------

    if not game_over:


        keys = pygame.key.get_pressed()

        # Change direction using arrow keys or WASD
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and direction != (0, 1):
            direction = (0, -1)

        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and direction != (0, -1):
            direction = (0, 1)

        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and direction != (1, 0):
            direction = (-1, 0)

        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and direction != (-1, 0):
            direction = (1, 0)

        # Move worm
        head_x = worm[0][0] + direction[0] * worm_speed
        head_y = worm[0][1] + direction[1] * worm_speed

        worm.insert(0, (head_x, head_y))

        # Check planet collision
        distance = math.hypot(
            head_x - planet["x"],
            head_y - planet["y"]
        )

        if distance < worm_radius + planet["radius"]:
            score += 10
            planet = create_planet()

            if score % 30 == 0:
                asteroids.append(create_asteroid())
        else:
            worm.pop()

        # Move asteroids
        for asteroid in asteroids:

            asteroid["x"] += asteroid["speed_x"]
            asteroid["y"] += asteroid["speed_y"]

            if asteroid["x"] <= 15 or asteroid["x"] >= WIDTH - 15:
                asteroid["speed_x"] *= -1

            if asteroid["y"] <= 15 or asteroid["y"] >= HEIGHT - 15:
                asteroid["speed_y"] *= -1

        # Screen boundary collision
        if head_x < 0 or head_x > WIDTH or head_y < 0 or head_y > HEIGHT:
            game_over = True

        # Self collision
        for segment in worm[4:]:

            distance = math.hypot(
                head_x - segment[0],
                head_y - segment[1]
            )

            if distance < worm_radius * 1.5:
                game_over = True

        # Asteroid collision
        for asteroid in asteroids:

            distance = math.hypot(
                head_x - asteroid["x"],
                head_y - asteroid["y"]
            )

            if distance < worm_radius + asteroid["radius"]:
                game_over = True

    # ---------------- DRAWING ----------------

    # Background
    screen.fill((10, 8, 25))

    # Stars
    for star in stars:
        pygame.draw.circle(screen, WHITE, star, 1)

    # Planet
    pygame.draw.circle(
        screen,
        planet["color"],
        (int(planet["x"]), int(planet["y"])),
        planet["radius"]
    )

    # Planet highlight
    pygame.draw.circle(
        screen,
        WHITE,
        (int(planet["x"] - 5), int(planet["y"] - 5)),
        3
    )

    # Asteroids
    for asteroid in asteroids:
        pygame.draw.circle(
            screen,
            (130, 130, 145),
            (int(asteroid["x"]), int(asteroid["y"])),
            asteroid["radius"]
        )

    # Worm body
    for i, segment in enumerate(worm):

        color = PURPLE if i == 0 else (120, 80, 210)

        pygame.draw.circle(
            screen,
            color,
            (int(segment[0]), int(segment[1])),
            worm_radius
        )

    # Worm eyes
    head = worm[0]

    pygame.draw.circle(
        screen, WHITE,
        (int(head[0] + 4), int(head[1] - 5)), 3
    )

    pygame.draw.circle(
        screen, BLACK,
        (int(head[0] + 5), int(head[1] - 5)), 1
    )

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (20, 20))

    # Game over screen
    if game_over:

        title = big_font.render("GAME OVER!", True, (255, 100, 120))
        message = font.render(f"Score: {score}", True, WHITE)
        restart = font.render("Press R to restart", True, WHITE)

        screen.blit(title, title.get_rect(center=(400, 240)))
        screen.blit(message, message.get_rect(center=(400, 310)))
        screen.blit(restart, restart.get_rect(center=(400, 370)))

    # IMPORTANT: Update screen EVERY FRAME
    pygame.display.flip()

# Close game
pygame.quit()
