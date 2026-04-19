import pygame
import math
from datetime import datetime

pygame.init()

# экран
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Clock")

# новый центр (чуть ниже)
center = (WIDTH // 2, HEIGHT // 2 + 80)
RADIUS = 250  # уменьшенный радиус

# фон (уменьшаем)
clock_img = pygame.image.load("mc.png").convert()
clock_img = pygame.transform.scale(clock_img, (RADIUS*2, RADIUS*2))

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 40)

def draw_ticks():
    for i in range(60):
        angle = math.radians(i * 6)
        
        # длина палочек
        if i % 5 == 0:
            length = 20
            width = 4
        else:
            length = 10
            width = 2

        x1 = center[0] + (RADIUS - length) * math.sin(angle)
        y1 = center[1] - (RADIUS - length) * math.cos(angle)

        x2 = center[0] + RADIUS * math.sin(angle)
        y2 = center[1] - RADIUS * math.cos(angle)

        pygame.draw.line(screen, (0, 0, 0), (x1, y1), (x2, y2), width)

def draw_hand(angle, length, width, color):
    angle_rad = math.radians(angle)
    
    x = center[0] + length * math.sin(angle_rad)
    y = center[1] - length * math.cos(angle_rad)

    pygame.draw.line(screen, color, center, (x, y), width)

running = True
while running:
    screen.fill((255, 255, 255))

    # рисуем фон
    rect = clock_img.get_rect(center=center)
    screen.blit(clock_img, rect)

    # палочки
    draw_ticks()

    now = datetime.now()

    hours = now.hour % 12
    minutes = now.minute
    seconds = now.second

    # углы
    hour_angle = (hours + minutes / 60) * 30
    minute_angle = (minutes + seconds / 60) * 6
    second_angle = seconds * 6

    # стрелки (теперь кодом)
    draw_hand(hour_angle, RADIUS * 0.5, 8, (0, 0, 0))
    draw_hand(minute_angle, RADIUS * 0.7, 5, (0, 0, 0))
    draw_hand(second_angle, RADIUS * 0.9, 2, (255, 0, 0))

    # центр
    pygame.draw.circle(screen, (0, 0, 0), center, 6)

    # время (чёрное)
    time_text = now.strftime("%H:%M:%S")
    text_surface = font.render(time_text, True, (0, 0, 0))
    screen.blit(text_surface, (WIDTH//2 - text_surface.get_width()//2, 20))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()