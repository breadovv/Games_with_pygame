import pygame
from random import randint

# Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
SNAKE_SIZE = 20  # Make snake size a constant for easier modification
APPLE_SIZE = 20
SPEED = 20  # Frames per second
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
DARK_GREEN = (10, 150, 0) # Darker green for better contrast

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game") # Set window title
clock = pygame.time.Clock()

def create_apple():

    x = randint(0, (SCREEN_WIDTH - APPLE_SIZE-100) // SNAKE_SIZE) * SNAKE_SIZE
    y = randint(0, (SCREEN_HEIGHT - APPLE_SIZE-100) // SNAKE_SIZE) * SNAKE_SIZE
    return pygame.Rect(x, y, APPLE_SIZE, APPLE_SIZE)

def reset_game():
    """Resets the game state."""
    global snake, direction, grow_snake, apple
    snake = [pygame.Rect(100, 100, SNAKE_SIZE, SNAKE_SIZE)]
    direction = 'RIGHT'
    grow_snake = False
    apple = create_apple()

def move_snake():
    """Moves the snake based on the current direction."""
    global grow_snake

    head = snake[0].copy()
    if direction == 'UP':
        head.move_ip(0, -SNAKE_SIZE)
    elif direction == 'DOWN':
        head.move_ip(0, SNAKE_SIZE)
    elif direction == 'LEFT':
        head.move_ip(-SNAKE_SIZE, 0)
    elif direction == 'RIGHT':
        head.move_ip(SNAKE_SIZE, 0)

    snake.insert(0, head)
    if not grow_snake:
        snake.pop()
    else:
        grow_snake = False

# Game loop
reset_game()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and direction != 'DOWN': direction = 'UP'
    if keys[pygame.K_s] and direction != 'UP': direction = 'DOWN'
    if keys[pygame.K_a] and direction != 'RIGHT': direction = 'LEFT'
    if keys[pygame.K_d] and direction != 'LEFT': direction = 'RIGHT'

    move_snake()

    # Collision with apple
    if snake[0].colliderect(apple):
        apple = create_apple()
        grow_snake = True

    # Collision with boundaries or self
    if not 0 <= snake[0].left < SCREEN_WIDTH or \
       not 0 <= snake[0].top < SCREEN_HEIGHT or \
       snake[0] in snake[1:]:  # Check for self-collision
        reset_game() # Reset the game instead of crashing

    # Drawing
    screen.fill(BLACK)
    for segment in snake:
        pygame.draw.rect(screen, DARK_GREEN, segment)
    pygame.draw.rect(screen, RED, apple)
    pygame.display.flip()

    clock.tick(SPEED)

pygame.quit()