
import pygame
import random

# Initialize pygame
pygame.init()

# ---------------- GAME SETTINGS ----------------

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("COSMIC WORM - Planet Eater")

clock = pygame.time.Clock()

# Colors
BLACK = (10, 8, 25)
WHITE = (255, 255, 255)
PURPLE = (170, 100, 255)

PLANET_COLORS = [
    (255, 100, 120),
    (100, 180, 255),
    (255, 200, 80),
    (130, 230, 160),
    (200, 130, 255)
]

font = pygame.font.SysFont("Arial", 25, bold=True)
big_font = pygame.font.SysFont("Arial", 50, bold=True)

# ---------------- WORM SETTINGS ----------------

# Each body segment is 20 pixels apart
worm = [
    (400, 300),
    (380, 300),
    (360, 300)
]

direction = (1, 0)

worm_radius = 10

# Worm moves once every 100 milliseconds
move_delay = 100
last_move = pygame.time.get_ticks()

# ---------------- PLANET SETTINGS ----------------

def create_planet():

    # Choose a random position on the game grid
    while True:

        x = random.randrange(20, WIDTH - 20, 20)
        y = random.randrange(20, HEIGHT - 20, 20)

        # Don't spawn a planet inside the worm
        if (x, y) not in worm:
            break

    return {
        "x": x,
        "y": y,
        "color": random.choice(PLANET_COLORS),
        "radius": random.randint(10, 16)
    }


planet = create_planet()

# ---------------- ASTEROIDS ----------------

def create_asteroid():

    return {
        "x": random.randint(30, WIDTH - 30),
        "y": random.randint(30, HEIGHT - 30),
        "speed_x": random.choice([-2, 2]),
        "speed_y": random.choice([-2, 2]),
        "radius": 14
    }


asteroids = [create_asteroid() for _ in range(3)]

# ---------------- BACKGROUND STARS ----------------

stars = []

for i in range(100):

    stars.append((
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT)
    ))

# ---------------- GAME VARIABLES ----------------

score = 0
running = True

# ---------------- RESET FUNCTION ----------------

def reset_game():

    global worm, direction, planet
    global asteroids, score, last_move

    worm = [
        (400, 300),
        (380, 300),
        (360, 300)
    ]

    direction = (1, 0)

    score = 0

    planet = create_planet()

    asteroids = [create_asteroid() for _ in range(3)]

    last_move = pygame.time.get_ticks()


# ---------------- MAIN GAME LOOP ----------------

while running:

    clock.tick(60)

    # ---------------- KEYBOARD CONTROLS ----------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Move UP
            if event.key in (pygame.K_UP, pygame.K_w):

                if direction != (0, 1):
                    direction = (0, -1)

            # Move DOWN
            elif event.key in (pygame.K_DOWN, pygame.K_s):

                if direction != (0, -1):
                    direction = (0, 1)

            # Move LEFT
            elif event.key in (pygame.K_LEFT, pygame.K_a):

                if direction != (1, 0):
                    direction = (-1, 0)

            # Move RIGHT
            elif event.key in (pygame.K_RIGHT, pygame.K_d):

                if direction != (-1, 0):
                    direction = (1, 0)

            # Press R to restart
            elif event.key == pygame.K_r:
                reset_game()

    # ---------------- WORM MOVEMENT ----------------

    current_time = pygame.time.get_ticks()

    # Move worm at fixed intervals
    if current_time - last_move >= move_delay:

        last_move = current_time

        # Calculate new head position
        head_x = worm[0][0] + direction[0] * 20
        head_y = worm[0][1] + direction[1] * 20

        # Wrap around the screen
        head_x = head_x % WIDTH
        head_y = head_y % HEIGHT

        new_head = (head_x, head_y)

        # Add new head
        worm.insert(0, new_head)

        # ---------------- PLANET COLLISION ----------------

        if new_head == (planet["x"], planet["y"]):

            # Increase score
            score += 10

            # Create a new planet
            planet = create_planet()

            # Do NOT remove the tail.
            # This makes the worm grow!

        else:

            # Remove last segment to maintain worm length
            worm.pop()

        # NOTE:
        # Self-collision and asteroid collision are
        # temporarily disabled to prevent false game overs.

    # ---------------- ASTEROID MOVEMENT ----------------

    for asteroid in asteroids:

        asteroid["x"] += asteroid["speed_x"]
        asteroid["y"] += asteroid["speed_y"]

        # Bounce off screen edges
        if asteroid["x"] <= 15 or asteroid["x"] >= WIDTH - 15:
            asteroid["speed_x"] *= -1

        if asteroid["y"] <= 15 or asteroid["y"] >= HEIGHT - 15:
            asteroid["speed_y"] *= -1

    # ---------------- DRAW BACKGROUND ----------------

    screen.fill(BLACK)

    # Draw stars
    for star in stars:

        pygame.draw.circle(
            screen,
            WHITE,
            star,
            1
        )

    # ---------------- DRAW PLANET ----------------

    pygame.draw.circle(
        screen,
        planet["color"],
        (planet["x"], planet["y"]),
        planet["radius"]
    )

    # Planet highlight
    pygame.draw.circle(
        screen,
        WHITE,
        (planet["x"] - 4, planet["y"] - 4),
        3
    )

    # ---------------- DRAW ASTEROIDS ----------------

    for asteroid in asteroids:

        pygame.draw.circle(
            screen,
            (130, 130, 145),
            (int(asteroid["x"]), int(asteroid["y"])),
            asteroid["radius"]
        )

    # ---------------- DRAW WORM ----------------

    for i, segment in enumerate(worm):

        # Purple head, lighter body
        color = PURPLE if i == 0 else (120, 80, 210)

        pygame.draw.circle(
            screen,
            color,
            segment,
            worm_radius
        )

    # Draw eyes based on direction
    head_x, head_y = worm[0]

    eye_x = head_x + direction[0] * 4
    eye_y = head_y + direction[1] * 4

    pygame.draw.circle(
        screen,
        WHITE,
        (eye_x - 3, eye_y - 3),
        3
    )

    pygame.draw.circle(
        screen,
        WHITE,
        (eye_x + 3, eye_y + 3),
        3
    )

    # ---------------- SCORE DISPLAY ----------------

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    planets_text = font.render(
        f"Planets eaten: {score // 10}",
        True,
        WHITE
    )

    screen.blit(score_text, (20, 20))
    screen.blit(planets_text, (20, 55))

    # Game title
    title = font.render(
        "COSMIC WORM",
        True,
        PURPLE
    )

    screen.blit(title, (WIDTH - 220, 20))

    # Update screen
    pygame.display.flip()


# ---------------- CLOSE GAME ----------------

pygame.quit()
