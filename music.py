import pygame
import sys

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

font_small = pygame.font.SysFont("Arial", 20)
font_big = pygame.font.SysFont("Arial", 36)

playlist = [
    "I Thought I Saw Your Face Today.mp3",
    "Sailor Song.mp3"
]

current_track = 0
paused = False

def load_track(index):
    pygame.mixer.music.load(playlist[index])
    pygame.mixer.music.play()

def play():
    pygame.mixer.music.play()

def pause():
    global paused
    if paused:
        pygame.mixer.music.unpause()
        paused = False
    else:
        pygame.mixer.music.pause()
        paused = True

def stop():
    pygame.mixer.music.stop()

def next_track():
    global current_track
    current_track = (current_track + 1) % len(playlist)
    load_track(current_track)

def prev_track():
    global current_track
    current_track = (current_track - 1) % len(playlist)
    load_track(current_track)

def draw_button(rect, text):
    pygame.draw.rect(screen, (170, 240, 170), rect, border_radius=12)
    label = font_small.render(text, True, (0, 0, 0))
    screen.blit(label, (rect.x + 10, rect.y + 8))

def get_length():
    try:
        sound = pygame.mixer.Sound(playlist[current_track])
        return sound.get_length()
    except:
        return 1

def format_time(sec):
    m = int(sec // 60)
    s = int(sec % 60)
    return f"{m:02}:{s:02}"

# старт
load_track(current_track)

clock = pygame.time.Clock()

buttons = {
    "play": pygame.Rect(50, 400, 90, 40),
    "pause": pygame.Rect(150, 400, 90, 40),
    "stop": pygame.Rect(250, 400, 90, 40),
    "next": pygame.Rect(350, 400, 90, 40),
    "prev": pygame.Rect(450, 400, 90, 40),
    "quit": pygame.Rect(550, 400, 90, 40),
}

running = True
while running:
    screen.fill((255, 255, 255))

    # текст
    screen.blit(font_small.render("Now playing:", True, (0,0,0)), (50, 40))
    name = playlist[current_track].replace(".mp3", "")
    screen.blit(font_big.render(name, True, (0,0,0)), (50, 70))

    # прогресс
    length = get_length()
    pos = pygame.mixer.music.get_pos() / 1000
    if pos < 0:
        pos = 0

    progress = min(pos / length, 1)

    # ползунок
    pygame.draw.rect(screen, (200,200,200), (100, 250, 600, 6))
    pygame.draw.rect(screen, (100,200,100), (100, 250, 600 * progress, 6))

    # время
    time_text = f"{format_time(pos)} / {format_time(length)}"
    screen.blit(font_small.render(time_text, True, (0,0,0)), (100, 270))

    # кнопки
    draw_button(buttons["play"], "Play")
    draw_button(buttons["pause"], "Pause")
    draw_button(buttons["stop"], "Stop")
    draw_button(buttons["next"], "Next")
    draw_button(buttons["prev"], "Prev")
    draw_button(buttons["quit"], "Quit")

    # подсказки клавиш
    controls = "SPACE: Play/Pause | S: Stop | ←/→: Prev/Next | ESC: Quit"
    screen.blit(font_small.render(controls, True, (210,210,210)), (50, 350))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if buttons["play"].collidepoint(event.pos):
                play()
            elif buttons["pause"].collidepoint(event.pos):
                pause()
            elif buttons["stop"].collidepoint(event.pos):
                stop()
            elif buttons["next"].collidepoint(event.pos):
                next_track()
            elif buttons["prev"].collidepoint(event.pos):
                prev_track()
            elif buttons["quit"].collidepoint(event.pos):
                running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pause()
            elif event.key == pygame.K_s:
                stop()
            elif event.key == pygame.K_RIGHT:
                next_track()
            elif event.key == pygame.K_LEFT:
                prev_track()
            elif event.key == pygame.K_ESCAPE:
                running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()