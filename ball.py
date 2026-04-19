import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Ball Game")

clock = pygame.time.Clock()

# шар
radius = 25
x = WIDTH // 2
y = HEIGHT // 2

# скорость
vx = 0
vy = 0

acceleration = 0.8     # разгон
friction = 0.9         # инерция (замедление)
max_speed = 8          # ограничение скорости

running = True
while running:
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # удержание клавиш
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        vx -= acceleration
    if keys[pygame.K_RIGHT]:
        vx += acceleration
    if keys[pygame.K_UP]:
        vy -= acceleration
    if keys[pygame.K_DOWN]:
        vy += acceleration

    # ограничение скорости
    vx = max(-max_speed, min(max_speed, vx))
    vy = max(-max_speed, min(max_speed, vy))

    # движение
    x += vx
    y += vy

    # инерция (замедление)
    vx *= friction
    vy *= friction

    # границы (не выходит за экран)
    if x - radius < 0:
        x = radius
        vx = 0
    if x + radius > WIDTH:
        x = WIDTH - radius
        vx = 0
    if y - radius < 0:
        y = radius
        vy = 0
    if y + radius > HEIGHT:
        y = HEIGHT - radius
        vy = 0

    # рисуем шар
    pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), radius)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()