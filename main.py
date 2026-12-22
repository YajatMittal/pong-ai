import pygame

# Initialize Pygame
pygame.init()

# Window dimensions
WIDTH = 800
HEIGHT = 600

# Create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong AI")

# Game loop
running = True
clock = pygame.time.Clock()

while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Game Logic


    # Draw everything
    screen.fill((0, 0, 0))
    
    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()