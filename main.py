import pygame

# Constants
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Window dimensions
WIDTH = 800
HEIGHT = 600
SCREEN_BORDER = 7

# Class definitions
class Paddle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = WHITE
        self.width = 20
        self.height = 100

    def move_up(self):
        pass

    def move_down(self):
        pass

    def draw(self, screen):
        rect = (self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)

class Ball:
    pass

class Game:
    pass

# General Functions
def draw_dotted_line(screen):
    dash_height = 22
    gap = 22
    y = SCREEN_BORDER

    for i in range(15):
        pygame.draw.line(screen, WHITE, (400, y), (400, y + dash_height), 10)
        y += dash_height + gap

# Initialize Pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong AI")

# Initialize objects
left_paddle = Paddle(20, 250)
right_paddle = Paddle(760, 250)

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

    pygame.draw.rect(screen, WHITE, (0, 0, WIDTH, HEIGHT), width=SCREEN_BORDER)
    draw_dotted_line(screen)

    left_paddle.draw(screen)
    right_paddle.draw(screen)

    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()