import pygame
import random

# ================== INIT ==================
pygame.init()
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fox Hopper")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# ================== COLORS ==================
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# ================== PLAYER ==================
fox_width = 50
fox_height = 50
fox_x = 100
fox_y = HEIGHT - fox_height - 50
fox_vel_y = 0
gravity_base = 1
gravity = gravity_base
jump_power = -15
on_ground = True

# ================== OBSTACLE ==================
ob_width = 40
ob_height = 60
ob_x = WIDTH
ob_y = HEIGHT - ob_height - 50
ob_speed = 7

# ================== DIFFICULTY ==================
speed_increase = 0.3
max_speed = 15

# ================== SCORE ==================
score = 0

# ================== GAME STATE ==================
running = True
game_over = False

# ================== MAIN LOOP ==================
while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground and not game_over:
                fox_vel_y = jump_power
                on_ground = False

            if event.key == pygame.K_r and game_over:
                fox_y = HEIGHT - fox_height - 50
                fox_vel_y = 0
                ob_x = WIDTH
                score = 0
                ob_speed = 7
                gravity = gravity_base
                game_over = False

    if not game_over:
        # ===== FOX PHYSICS =====
        fox_vel_y += gravity
        fox_y += fox_vel_y

        if fox_y >= HEIGHT - fox_height - 50:
            fox_y = HEIGHT - fox_height - 50
            fox_vel_y = 0
            on_ground = True

        # ===== OBSTACLE MOVE =====
        ob_x -= ob_speed
        if ob_x < -ob_width:
            ob_x = WIDTH + random.randint(150, 300)
            score += 1

            # Increase difficulty
            if ob_speed < max_speed:
                ob_speed += speed_increase

            gravity = gravity_base + score * 0.05

        # ===== COLLISION =====
        fox_rect = pygame.Rect(fox_x, fox_y, fox_width, fox_height)
        ob_rect = pygame.Rect(ob_x, ob_y, ob_width, ob_height)

        if fox_rect.colliderect(ob_rect):
            game_over = True

    # ===== DRAW =====
    pygame.draw.rect(screen, ORANGE, fox_rect)   # Fox
    pygame.draw.rect(screen, GREEN, ob_rect)     # Obstacle
    pygame.draw.rect(screen, BLACK, (0, HEIGHT - 50, WIDTH, 50))  # Ground

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    if game_over:
        over_text = font.render("Game Over - Press R to Restart", True, RED)
        screen.blit(over_text, (200, HEIGHT // 2))

    pygame.display.update()

pygame.quit()