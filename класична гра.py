from pygame import *
from random import randint

init()
mixer.init()

# -----------------------
# Налаштування вікна
# -----------------------
window_size = (1200, 800)
window = display.set_mode(window_size)
display.set_caption("Flappy Bird")
clock = time.Clock()

# -----------------------
# Фонова музика
# -----------------------
mixer.music.load("music.mp3")
mixer.music.set_volume(0.4)   # гучність
mixer.music.play(-1)          # -1 = грає безкінечно

# -----------------------
# Завантаження картинок
# -----------------------
bird_img = image.load("bird.png")
pipe_img = image.load("pipe.png")

bird_img = transform.scale(bird_img, (100, 100))

pipe_img = transform.scale(pipe_img, (140, 500))
pipe_img_top = transform.flip(pipe_img, False, True)

# -----------------------
# Пташка
# -----------------------
player_rect = Rect(150, window_size[1]//2 - 100, 100, 100)

# -----------------------
# Клас труб
# -----------------------
class Pipe:

    def __init__(self, x, height, gap=280):

        self.top_rect = Rect(x, 0, 140, height)

        self.bottom_rect = Rect(
            x,
            height + gap,
            140,
            window_size[1] - (height + gap)
        )

    def move(self):
        self.top_rect.x -= 10
        self.bottom_rect.x -= 10

    def draw(self):

        top_img = transform.scale(pipe_img_top, (140, self.top_rect.h))
        bottom_img = transform.scale(pipe_img, (140, self.bottom_rect.h))

        window.blit(top_img, self.top_rect)
        window.blit(bottom_img, self.bottom_rect)

# -----------------------
# Генерація труб
# -----------------------
def generate_pipes(count):

    pipes = []

    start_x = window_size[0]

    for i in range(count):

        height = randint(50, 440)

        pipes.append(Pipe(start_x, height))

        start_x += 650

    return pipes


pipes = generate_pipes(20)

# -----------------------
# Шрифт
# -----------------------
main_font = font.Font(None, 100)

score = 0
lose = False
y_vel = 2

# -----------------------
# Головний цикл гри
# -----------------------
while True:

    for e in event.get():

        if e.type == QUIT:
            quit()

    window.fill("skyblue")

    # малюємо пташку
    window.blit(bird_img, player_rect)

    # хитбокс
    bird_hitbox = player_rect.inflate(-30, -30)

    # труби
    for pipe in pipes[:]:

        if not lose:
            pipe.move()

        pipe.draw()

        if pipe.top_rect.x <= -140:
            pipes.remove(pipe)
            score += 1

        if bird_hitbox.colliderect(pipe.top_rect) or bird_hitbox.colliderect(pipe.bottom_rect):
            lose = True

    if len(pipes) < 10:
        pipes += generate_pipes(10)

    # рахунок
    score_text = main_font.render(str(score), True, "black")

    window.blit(
        score_text,
        (window_size[0]//2 - score_text.get_width()//2, 40)
    )

    display.update()

    clock.tick(60)

    keys = key.get_pressed()

    if keys[K_w] and not lose:
        player_rect.y -= 15

    if keys[K_s] and not lose:
        player_rect.y += 15

    # рестарт
    if keys[K_r] and lose:

        lose = False
        score = 0
        pipes = generate_pipes(20)

        player_rect.y = window_size[1]//2 - 100
        y_vel = 2

    if player_rect.y >= window_size[1] - player_rect.h:
        lose = True

    # падіння
    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1