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
        self.width = 19
        self.height = 100
        self.speed = 5

    def move_up(self):
        if (self.y - self.speed) >= SCREEN_BORDER:
            self.y -= self.speed

    def move_down(self):
        if (self.y + self.speed) <= (HEIGHT - SCREEN_BORDER - self.height):
            self.y += self.speed

    def draw(self, screen):
        rect = (self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y 
        self.width = 13
        self.height = 13
        self.speed_x = 5
        self.speed_y = 5
        self.color = WHITE

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        if self.x <= SCREEN_BORDER or self.x >= (WIDTH - SCREEN_BORDER - self.width):
            self.speed_x = -self.speed_x

        if self.y <= SCREEN_BORDER or self.y >= (HEIGHT - SCREEN_BORDER - self.height):
                    self.speed_y = -self.speed_y

              
    def draw(self, screen):
        rect = (self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)

    def reset(self):
        self.x = 394
        self.y = 294
      


class Game:
    pass

# General Functions
def draw_dotted_line(screen):
    dash_height = 22
    gap = 22
    y = SCREEN_BORDER

    for i in range(15):
        pygame.draw.line(screen, WHITE, (400, y), (400, y + dash_height), 9)
        y += dash_height + gap

# Initialize Pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong AI")

# Initialize objects
left_paddle = Paddle(25, 250)
right_paddle = Paddle(755, 250)
ball = Ball(394, 294)

# Game loop
running = True
clock = pygame.time.Clock()

while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Game Logic
    ball.move()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        left_paddle.move_up()

    if keys[pygame.K_s]:
        left_paddle.move_down()

    if keys[pygame.K_UP]:
        right_paddle.move_up()

    if keys[pygame.K_DOWN]:
        right_paddle.move_down()

    # Draw everything
    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, WHITE, (0, 0, WIDTH, HEIGHT), width=SCREEN_BORDER)
    draw_dotted_line(screen)

    left_paddle.draw(screen)
    right_paddle.draw(screen)
    ball.draw(screen)

    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()