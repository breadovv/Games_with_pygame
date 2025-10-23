import pygame
from random import randint


def brick_draw():
    hole = randint(100, 300)


    brick_up_img = pygame.image.load('brick_up.png')
    brick_down_img = pygame.image.load('brick_down.png')


    brick_up_img = pygame.transform.scale(brick_up_img, (100, hole))
    brick_down_img = pygame.transform.scale(brick_down_img, (100, screen_height - hole - 200))


    brick_up_rect = brick_up_img.get_rect(topleft=(screen_width, 0))
    brick_down_rect = brick_down_img.get_rect(topleft=(screen_width, hole + 200))

    return (brick_up_img, brick_up_rect), (brick_down_img, brick_down_rect)



pygame.init()
screen_width, screen_height = 1200, 700
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird Clone")


bc = pygame.image.load('sky.png')
bird = pygame.image.load('bird.png')
bird = pygame.transform.scale(bird, (60, 50))

bird_width, bird_height = bird.get_size()
rect = pygame.Rect(100, screen_height // 2, bird_width, bird_height)

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

score = 0


brick_up, brick_down = brick_draw()


gravity = 1
jump_strength = 8
velocity_y = 0


font = pygame.font.Font(None, 50)


running = True
game_over = False

clock = pygame.time.Clock()

while running:
    screen.blit(bc, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Управление птицей
    if keys[pygame.K_SPACE]:
        velocity_y = -jump_strength


    velocity_y += gravity
    rect.y += velocity_y


    if rect.bottom > screen_height:
        game_over = True
    if rect.top < 0:
        game_over = True


    brick_up[1].x -= 6
    brick_down[1].x -= 6


    if brick_up[1].right < 0:
        brick_up, brick_down = brick_draw()
        score += 1


    if rect.colliderect(brick_up[1]) or rect.colliderect(brick_down[1]):
        game_over = True


    screen.blit(bird, (rect.x, rect.y))
    screen.blit(brick_up[0], brick_up[1].topleft)
    screen.blit(brick_down[0], brick_down[1].topleft)


    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (50, 50))


    if game_over:
        game_over_text = font.render("Game Over! Press R to Restart", True, RED)
        screen.blit(game_over_text, (screen_width // 2 - 200, screen_height // 2))

        pygame.display.flip()


        waiting_for_restart = True
        while waiting_for_restart:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    waiting_for_restart = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    rect.y = screen_height // 2
                    velocity_y = 0
                    brick_up, brick_down = brick_draw()
                    score = 0
                    game_over = False
                    waiting_for_restart = False


        rect.y = screen_height // 2
        velocity_y = 0
        brick_up, brick_down = brick_draw()
        score = 0
        game_over = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
