
import pygame
import random
import math

# Initialize pygame
pygame.init()

# ---------------- 1. GAME SETTINGS ----------------

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("COSMIC WORM - The Planet Eater")

clock = pygame.time.Clock()

# Colors
BLACK = (10, 8, 25)
WHITE = (255, 255, 255)
PURPLE = (170, 100, 255)
RED = (255, 90, 120)

PLANET_COLORS = [
    (255, 100, 120),
    (100, 180, 255),
    (255, 200, 80),
    (130, 230, 160),
    (200, 130, 255)
]

# Fonts
font = pygame.font.SysFont("Arial", 25, bold=True)
big_font = pygame.font.SysFont("Arial", 50, bold=True)


# ---------------- 2. LOAD GAME LOGO ----------------

# Load your uploaded pixel-art image
logo = pygame.image.load("Cosmic_Worm_Pixel_Logo-removebg-preview.png").convert()

# Resize logo to fit the top-right corner
logo = pygame.transform.smoothscale(logo, (190, 113))


# ---------------- 3. WORM SETTINGS ----------------

worm_radius = 10
worm_speed = 20

worm = [
    (400, 300),
    (380, 300),
    (360, 300)
]

# Initial direction: RIGHT
direction = (1, 0)

# Worm movement timing
move_delay = 100
last_move = pygame.time.get_ticks()


# ---------------- 4. PLANET SETTINGS ----------------

def create_planet():

    # Generate a planet at a random grid position
    while True:

        x = random.randrange(20, WIDTH - 20, 20)
        y = random.randrange(20, HEIGHT - 20, 20)

        # Avoid spawning inside the worm
        if (x, y) not in worm:

            return {
                "x": x,
                "y": y,
                "color": random.choice(PLANET_COLORS),
                "radius": random.randint(10, 16)
            }


planet = create_planet()


# ---------------- 5. ASTEROID SETTINGS ----------------

def create_asteroid():

    # Keep new asteroids away from the worm
    while True:

        x = random.randint(40, WIDTH - 40)
        y = random.randint(40, HEIGHT - 40)

        distance = math.hypot(x - worm[0][0], y - worm[0][1])

        if distance > 120:
            break

    return {
        "x": x,
        "y": y,
        "speed_x": random.choice([-2, 2]),
        "speed_y": random.choice([-2, 2]),
        "radius": 14
    }


asteroids = [create_asteroid() for _ in range(3)]


# ---------------- 6. BACKGROUND STARS ----------------

stars = []

for i in range(100):

    stars.append((
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT)
    ))


# ---------------- 7. GAME VARIABLES ----------------

score = 0
game_over = False
running = True


# ---------------- 8. RESET GAME FUNCTION ----------------

def reset_game():

    global worm, direction, score
    global planet, asteroids
    global game_over, last_move

    # Reset worm
    worm = [
        (400, 300),
        (380, 300),
        (360, 300)
    ]

    direction = (1, 0)
    score = 0

    # Reset planets and asteroids
    planet = create_planet()
    asteroids = [create_asteroid() for _ in range(3)]

    game_over = False
    last_move = pygame.time.get_ticks()


# ---------------- 9. MAIN GAME LOOP ----------------

while running:

    clock.tick(60)

    # ---------------- KEYBOARD CONTROLS ----------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Restart game after losing
            if game_over and event.key == pygame.K_r:

                reset_game()

            elif not game_over:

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


    # ---------------- 10. WORM MOVEMENT ----------------

    current_time = pygame.time.get_ticks()

    if not game_over and current_time - last_move >= move_delay:

        last_move = current_time

        # Calculate new head position
        head_x = worm[0][0] + direction[0] * worm_speed
        head_y = worm[0][1] + direction[1] * worm_speed

        # Wrap around screen boundaries
        head_x %= WIDTH
        head_y %= HEIGHT

        new_head = (head_x, head_y)

        # Add new head
        worm.insert(0, new_head)


        # ---------------- 11. EAT PLANETS ----------------

        if new_head == (planet["x"], planet["y"]):

            score += 10

            # Generate a new planet
            planet = create_planet()

            # Add another asteroid every 50 points
            if score % 50 == 0:
                asteroids.append(create_asteroid())

            # Don't remove tail: worm grows!

        else:

            # Remove last segment
            worm.pop()


        # ---------------- 12. MOVE ASTEROIDS ----------------

        for asteroid in asteroids:

            asteroid["x"] += asteroid["speed_x"]
            asteroid["y"] += asteroid["speed_y"]

            # Bounce off horizontal boundaries
            if asteroid["x"] <= 15 or asteroid["x"] >= WIDTH - 15:
                asteroid["speed_x"] *= -1

            # Bounce off vertical boundaries
            if asteroid["y"] <= 15 or asteroid["y"] >= HEIGHT - 15:
                asteroid["speed_y"] *= -1


        # ---------------- 13. SELF COLLISION ----------------

        head = worm[0]

        # Ignore the first few segments near the head
        for segment in worm[4:]:

            distance = math.hypot(
                head[0] - segment[0],
                head[1] - segment[1]
            )

            if distance < worm_radius * 1.5:

                game_over = True
                break


        # ---------------- 14. ASTEROID COLLISION ----------------

        if not game_over:

            for asteroid in asteroids:

                distance = math.hypot(
                    head[0] - asteroid["x"],
                    head[1] - asteroid["y"]
                )

                if distance < worm_radius + asteroid["radius"]:










                    game_over = True
                    break


    # ---------------- 15. DRAW BACKGROUND ----------------

    screen.fill(BLACK)

    # Draw stars
    for star in stars:

        pygame.draw.circle(
            screen,
            WHITE,
            star,
            1
        )


    # ---------------- 16. DRAW PLANET ----------------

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


    # ---------------- 17. DRAW ASTEROIDS ----------------

    for asteroid in asteroids:

        pygame.draw.circle(
            screen,
            (130, 130, 145),
            (int(asteroid["x"]), int(asteroid["y"])),
            asteroid["radius"]
        )


    # ---------------- 18. DRAW WORM ----------------

    for i, segment in enumerate(worm):

        # Different colors for head and body
        color = PURPLE if i == 0 else (120, 80, 210)

        pygame.draw.circle(
            screen,
            color,
            segment,
            worm_radius
        )

    # Draw worm eyes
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


    # ---------------- 19. DISPLAY SCORE ----------------

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    planets_text = font.render(
        f"Planets Eaten: {score // 10}",
        True,
        WHITE
    )

    screen.blit(score_text, (20, 20))
    screen.blit(planets_text, (20, 55))


    # ---------------- 20. DISPLAY LOGO ----------------

    # Replace plain text title with your pixel-art logo
    screen.blit(logo, (WIDTH - 200, 5))


    # ---------------- 21. GAME OVER SCREEN ----------------

    if game_over:

        # Dark transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(190)
        overlay.fill(BLACK)

        screen.blit(overlay, (0, 0))

        # Game over title
        title = big_font.render(
            "GAME OVER!",
            True,
            RED
        )

        # Final score
        final_score = font.render(
            f"Final Score: {score}",
            True,
            WHITE
        )

        # Restart instruction
        restart = font.render(
            "Press R to Restart",
            True,
            (180, 180, 255)
        )

        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, 240))
        )

        screen.blit(
            final_score,
            final_score.get_rect(center=(WIDTH // 2, 310))
        )

        screen.blit(
            restart,
            restart.get_rect(center=(WIDTH // 2, 370))
        )


    # ---------------- 22. UPDATE DISPLAY ----------------

    pygame.display.flip()


# Close pygame
pygame.quit()
