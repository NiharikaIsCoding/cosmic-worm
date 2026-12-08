
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pygame Test")

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill screen with purple
    screen.fill((80, 30, 120))

    # Draw a white circle
    pygame.draw.circle(screen, (255, 255, 255), (400, 300), 50)

    # Display text
    font = pygame.font.SysFont("Arial", 35)
    text = font.render("Pygame is Working!", True, (255, 255, 255))
    screen.blit(text, (280, 400))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
