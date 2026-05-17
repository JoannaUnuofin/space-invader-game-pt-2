import math
import random
import pygame

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27

# Initialize Pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Background
background = pygame.image.load('background.png')

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

# Player
playerImg = pygame.image.load('player.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for _i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

# Bullet
bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = PLAYER_START_Y
bulletX_change = 0
bulletY_change = BULLET_SPEED_Y
bullet_state = "ready"

# Score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10

# Game Over Text
over_font = pygame.font.Font('freesansbold.ttf', 64)

# Game state
game_over = False

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_screen():
    """Display interactive game over screen with restart button"""
    # Darken the screen
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # Draw Game Over text
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    text_rect = over_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
    screen.blit(over_text, text_rect)

    # Draw final score
    score_text = font.render("Final Score: " + str(score_value), True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
    screen.blit(score_text, score_rect)

    # Draw restart button
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    button_x = SCREEN_WIDTH // 2 - 100
    button_y = 350
    button_width = 200
    button_height = 50

    # Check if mouse is over button
    if button_x < mouse[0] < button_x + button_width and button_y < mouse[1] < button_y + button_height:
        pygame.draw.rect(screen, (0, 200, 0), (button_x, button_y, button_width, button_height))
        if click[0] == 1:
            return True  # Restart game
    else:
        pygame.draw.rect(screen, (0, 100, 0), (button_x, button_y, button_width, button_height))

    # Draw button border and text
    pygame.draw.rect(screen, (255, 255, 255), (button_x, button_y, button_width, button_height), 2)
    button_text = font.render("PLAY AGAIN", True, (255, 255, 255))
    button_text_rect = button_text.get_rect(center=(button_x + button_width // 2, button_y + button_height // 2))
    screen.blit(button_text, button_text_rect)

    # Instructions
    inst_text = font.render("Press R to restart or ESC to quit", True, (200, 200, 200))
    inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH // 2, 450))
    screen.blit(inst_text, inst_rect)

    return False

def reset_game():
    """Reset all game variables"""
    global score_value, playerX, playerY, bullet_state, game_over
    global enemyX, enemyY, enemyX_change, enemyY_change, bulletX, bulletY

    score_value = 0
    playerX = PLAYER_START_X
    playerY = PLAYER_START_Y
    bullet_state = "ready"
    bulletX = 0
    bulletY = PLAYER_START_Y
    game_over = False

    # Reset enemies
    for i in range(num_of_enemies):
        enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
        enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)
        enemyX_change[i] = ENEMY_SPEED_X
        enemyY_change[i] = ENEMY_SPEED_Y

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)
    return distance < COLLISION_DISTANCE

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    playerX_change = -5
                if event.key == pygame.K_RIGHT:
                    playerX_change = 5
                if event.key == pygame.K_SPACE and bullet_state == "ready":
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)
            if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                playerX_change = 0
        else:
            # Handle keys when game is over
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # Press R to restart
                    reset_game()
                if event.key == pygame.K_ESCAPE:  # Press ESC to quit
                    running = False

    if not game_over:
        # Player Movement
        playerX += playerX_change
        playerX = max(0, min(playerX, SCREEN_WIDTH - 64))

        # Enemy Movement
        for i in range(num_of_enemies):
            if enemyY[i] > 340:  # Game Over Condition
                game_over = True
                break

            enemyX[i] += enemyX_change[i]
            if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - 64:
                enemyX_change[i] *= -1
                enemyY[i] += enemyY_change[i]

            # Collision Check
            if bullet_state == "fire" and isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
                bulletY = PLAYER_START_Y
                bullet_state = "ready"
                score_value += 1
                enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
                enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)

            enemy(enemyX[i], enemyY[i], i)

        # Bullet Movement
        if bulletY <= 0:
            bulletY = PLAYER_START_Y
            bullet_state = "ready"
        elif bullet_state == "fire":
            fire_bullet(bulletX, bulletY)
            bulletY -= bulletY_change

        player(playerX, playerY)
        show_score(textX, textY)
    else:
        # Show game over screen and check if restart button is clicked
        if game_over_screen():
            reset_game()

    pygame.display.update()
    clock.tick(60)  # Limit to 60 FPS

pygame.quit()