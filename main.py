import pygame
import random

# Initialize Pygame
pygame.init()

# Screen setup
screen_width = 400
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("LIZARD JUMP")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Lizard (just a rectangle for now)
lizard = pygame.Rect(200, 500, 30, 30)
lizard_speed = 0
gravity = 0.5

# Platforms (list of rectangles)
platforms = [pygame.Rect(random.randint(0, screen_width - 70), random.randint(0, screen_height), 70, 10)]

# Game loop
running = True
while running:
    screen.fill(WHITE)

    # Handle quitting
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move lizard (left/right with arrow keys)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        lizard.x -= 5
    if keys[pygame.K_RIGHT]:
        lizard.x += 5

    # Apply gravity
    lizard_speed += gravity
    lizard.y += lizard_speed

    # Bounce off platforms (very janky)
    for platform in platforms:
        pygame.draw.rect(screen, GREEN, platform)
        if lizard.colliderect(platform) and lizard_speed > 0:
            lizard_speed = -10  # Jump!

    # Draw lizard (red square = placeholder)
    pygame.draw.rect(screen, RED, lizard)

    pygame.display.update()
    pygame.time.delay(30)

pygame.quit()