from pygame import *
from random import randint

init()

window_size = 1200, 800
window = display.set_mode(window_size)
display.set_caption("Plane Game")
clock = time.Clock()

# Завантаження картинок
plane_img = image.load("plane.png")
column_img = image.load("column.png")

plane_img = transform.scale(plane_img, (120, 80))

player_rect = Rect(150, window_size[1]//2-100, 120, 80)


def generate_pipes(count, pipe_width=140, gap=280, min_height=100, max_height=450, distance=650):
    pipes = []
    start_x = window_size[0]

    for i in range(count):
        height = randint(min_height, max_height)

        top_pipe = Rect(start_x, 0, pipe_width, height)
        bottom_pipe = Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap))

        pipes.append(top_pipe)
        pipes.append(bottom_pipe)

        start_x += distance

    return pipes


pipes = generate_pipes(150)

main_font = font.Font(None, 100)

score = 0
lose = False
y_vel = 2

while True:

    for e in event.get():
        if e.type == QUIT:
            quit()

    window.fill('skyblue')

    # літак
    window.blit(plane_img, (player_rect.x, player_rect.y))

    for pipe in pipes[:]:

        if not lose:
            pipe.x -= 10

        # масштабування колони під висоту
        pipe_img_scaled = transform.scale(column_img, (pipe.w, pipe.h))
        window.blit(pipe_img_scaled, (pipe.x, pipe.y))

        if pipe.x <= -150:
            pipes.remove(pipe)
            score += 0.5

        if player_rect.colliderect(pipe):
            lose = True

    if len(pipes) < 8:
        pipes += generate_pipes(150)

    score_text = main_font.render(f'{int(score)}', True, 'black')
    center_text = window_size[0]//2 - score_text.get_rect().w
    window.blit(score_text, (center_text, 40))

    display.update()
    clock.tick(60)

    keys = key.get_pressed()

    if keys[K_w] and not lose:
        player_rect.y -= 15

    if keys[K_s] and not lose:
        player_rect.y += 15

    if keys[K_r] and lose:
        lose = False
        score = 0
        pipes = generate_pipes(150)
        player_rect.y = window_size[1]//2-100
        y_vel = 2

    if player_rect.y >= window_size[1] - player_rect.h:
        lose = True

    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1