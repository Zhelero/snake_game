import random
import pygame
import sys

pygame.init()

screen =pygame.display.set_mode((800, 600))
pygame.display.set_caption("Snake game")
clock = pygame.time.Clock()

background_color = (255, 0, 50)
counter = 0
radius = 20
font = pygame.font.SysFont('comicsans', 30)
font_bigger = pygame.font.SysFont('comicsans', 40)

def draw_button(text, x, y, w, h, active=False):
    rect = pygame.Rect(x, y, w, h)
    mouse = pygame.mouse.get_pos()

    hover = rect.collidepoint(mouse)

    if active:
        color = (120, 120, 0)
    elif hover:
        color = (80, 80, 0)
    else:
        color = (40, 40, 0)

    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, "white", rect, 2)

    label = font.render(text, True, (255, 255, 255))
    screen.blit(
        label,
        (x + (w - label.get_width()) // 2,
         y + (h - label.get_height()) / 2)
         )
    return rect

snake_x, snake_y = 400, 300
speed_x, speed_y = 0, 0
step = 20
step_easy = 20
step_medium = 30
step_hard = 40
difficulty = "Easy"

snake_body = [(snake_x, snake_y)]

food_x = random.randint(1, 39) * 20
food_y = random.randint(1, 29) * 20

show_start = True
menu = True
game_over = False
pause = False
settings = False


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos()

            if menu:
                if start_btn.collidepoint(mouse):
                    print("Start game")
                    menu = False

                if settings_btn.collidepoint(mouse):
                    print("Settings")
                    menu = False
                    settings = True

                if exit_btn.collidepoint(mouse):
                    pygame.quit()
                    sys.exit()

            elif settings:
                if easy_btn.collidepoint(mouse):
                    step = step_easy
                    difficulty = "Easy"

                if medium_btn.collidepoint(mouse):
                    step = step_medium
                    difficulty = "Medium"

                if hard_btn.collidepoint(mouse):
                    step = step_hard
                    difficulty = "Hard"

                if back_btn.collidepoint(mouse):
                    menu = True
                    settings = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and speed_x == 0:
                speed_x = -step
                speed_y = 0
            if event.key == pygame.K_RIGHT and speed_x == 0:
                speed_x = step
                speed_y = 0
            if event.key == pygame.K_UP and speed_y == 0:
                speed_y = -step
                speed_x = 0
            if event.key == pygame.K_DOWN and speed_y == 0:
                speed_y = step
                speed_x = 0
            if event.key == pygame.K_r:
                if game_over:
                    menu = True
                    game_over = False
                    counter = 0
                    snake_x, snake_y = 400, 300
                    speed_x, speed_y = 0, 0
                    snake_body = [(snake_x, snake_y)]
            if event.key == pygame.K_p:
                if not pause:
                    pause = True
                else:
                    pause = False

    if not menu and not settings and not game_over and not pause:
        snake_x += speed_x
        snake_y += speed_y

        snake_body.insert(0, (snake_x, snake_y))

        if snake_x < radius or snake_x > 800 - radius or snake_y < radius or snake_y > 600 - radius:
            game_over = True

        if snake_x == food_x and snake_y == food_y:
            counter += 1
            food_x = random.randint(1, 39) * 20
            food_y = random.randint(1, 29) * 20
        else:
            snake_body.pop()

    screen.fill(background_color)

    if menu:
        title = font_bigger.render("It's a SNAKE game", True, (255, 255, 255))
        x_title = (800 - title.get_width()) // 2
        screen.blit(title, (x_title, 100))

        start_btn = draw_button("Start game", 300, 220, 200, 60)
        settings_btn = draw_button("Settings", 300, 300, 200, 60)
        exit_btn = draw_button("Exit", 300, 380, 200, 60)

    elif settings:
        title = font_bigger.render("Settings", True, (255, 255, 255))
        x_title = (800 - title.get_width()) // 2
        screen.blit(title, (x_title, 100))

        subtitle = font.render(f"Difficulty level: {difficulty}", True, (255, 255, 255))
        x_subtitle = (800 - subtitle.get_width()) // 2
        screen.blit(subtitle, (x_subtitle, 160))

        easy_btn = draw_button("Easy", 300, 220, 200, 60, active=(difficulty == "Easy"))
        medium_btn = draw_button("Medium", 300, 300, 200, 60, active=(difficulty == "Medium"))
        hard_btn = draw_button("Hard", 300, 380, 200, 60, active=(difficulty == "Hard"))
        back_btn = draw_button("Back", 300, 460, 200, 60)

    elif game_over:
        screen.fill('black')
        text_end = font_bigger.render("GAME OVER", True, (255, 255, 255))
        text_counter = font.render(f"Result: {counter}", True, (255, 255, 255))
        text_restart = font.render("Press R to restart", True, (255, 255, 255))

        x_end = (800 - text_end.get_width()) // 2
        x_counter = (800 - text_counter.get_width()) // 2
        x_restart = (800 - text_restart.get_width()) // 2

        screen.blit(text_end, (x_end, 200))
        screen.blit(text_counter, (x_counter, 300))
        screen.blit(text_restart, (x_restart, 350))

    elif pause:
        text_pause = font.render("Pause", True, (255, 255, 255))
        x_pause = (800 - text_pause.get_width()) // 2
        screen.blit(text_pause, (x_pause, 300))

    else:
            head_x, head_y = snake_body[0]
            for segment in snake_body[3:]:
                dx = head_x - segment[0]
                dy = head_y - segment[1]

                distance_sq = dx * dx + dy * dy
                if distance_sq < (radius * 2) ** 2:
                    game_over = True

            game_counter = font.render(f"Result: {counter}", True, (255, 255, 255))
            screen.blit(game_counter, (20, 20))
            for segment in snake_body:
                pygame.draw.circle(screen, pygame.Color('black'), segment, radius)
            pygame.draw.circle(screen, pygame.Color('white'), (food_x, food_y), radius)

    pygame.display.flip()

    clock.tick(10)

pygame.quit()