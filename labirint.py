import pygame

#___DISPLAY_____
pygame.init()
screen_width, screen_height = 1400, 800
screen = pygame.display.set_mode((screen_width, screen_height))
#____COLORS______
WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
BLACK= (0,0,0)
#____OBJECTS_____
rect = pygame.Rect(30,30,30,30)

brick_1 = pygame.Rect(70,0,70,700)
brick_2 = pygame.Rect(210,100,190,700)
brick_3 = pygame.Rect(500,0,100,700)
brick_4 = pygame.Rect(700,100,100,700)
brick_5 = pygame.Rect(900,0,100,700)
brick_6 = pygame.Rect(1100,100,100,700)

finish = pygame.Rect(1250,700,100,100)
#______OBJECTS_2_______


brick_11 = pygame.Rect(100,0,100,700)
brick_21 = pygame.Rect(300,100,100,700)
brick_31 = pygame.Rect(500,0,100,700)
brick_41 = pygame.Rect(700,100,100,700)
brick_51 = pygame.Rect(900,0,100,700)
brick_61 = pygame.Rect(1100,100,100,700)

#_____FIRST LEVEL_____
next_level = False
clock = pygame.time.Clock()
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_w]: rect.y -= 20
    if pressed[pygame.K_s]: rect.y += 20
    if pressed[pygame.K_a]: rect.x -= 20
    if pressed[pygame.K_d]: rect.x += 20

    if rect.left < 0:
        rect.left = 0
    if rect.right > screen_width:
        rect.right = screen_width
    if rect.top < 0:
        rect.top = 0
    if rect.bottom > screen_height:
        rect.bottom = screen_height
    if (rect.colliderect(brick_1) or rect.colliderect(brick_2) or rect.colliderect(brick_3) or \
            rect.colliderect(brick_4) or rect.colliderect(brick_5) or rect.colliderect(brick_6)) :
        rect.x,rect.y = 30,30
    if rect.colliderect(finish):
        next_level = True
    screen.fill((0,0,0))
    pygame.draw.rect(screen,RED,rect)
    pygame.draw.rect(screen, BLUE, brick_1)
    pygame.draw.rect(screen, BLUE, brick_2)
    pygame.draw.rect(screen, BLUE, brick_3)
    pygame.draw.rect(screen, BLUE, brick_4)
    pygame.draw.rect(screen, BLUE, brick_5)
    pygame.draw.rect(screen, BLUE, brick_6)
    pygame.draw.rect(screen, YELLOW, finish)
    if next_level:
        break

    pygame.display.flip()
    clock.tick(70)
#_____SECOND LEVEL____
clock = pygame.time.Clock()
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_w]: rect.y -= 20
    if pressed[pygame.K_s]: rect.y += 20
    if pressed[pygame.K_a]: rect.x -= 20
    if pressed[pygame.K_d]: rect.x += 20

    if rect.left < 0:
        rect.left = 0
    if rect.right > screen_width:
        rect.right = screen_width
    if rect.top < 0:
        rect.top = 0
    if rect.bottom > screen_height:
        rect.bottom = screen_height
    if (rect.colliderect(brick_11) or rect.colliderect(brick_21) or rect.colliderect(brick_31) or \
            rect.colliderect(brick_41) or rect.colliderect(brick_51) or rect.colliderect(brick_61)):
        rect.x, rect.y = 30, 30

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, RED, rect)
    pygame.draw.rect(screen, BLUE, brick_11)
    pygame.draw.rect(screen, BLUE, brick_21)
    pygame.draw.rect(screen, BLUE, brick_31)
    pygame.draw.rect(screen, BLUE, brick_41)
    pygame.draw.rect(screen, BLUE, brick_51)
    pygame.draw.rect(screen, BLUE, brick_61)


    pygame.display.flip()
    clock.tick(70)
