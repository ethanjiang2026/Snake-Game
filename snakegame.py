import pygame as py
import apple
import snake

def collisions(x1, y1, w1, h1, x2, y2, w2, h2): 
    if x1 + w1 > x2 and x2 + w2 > x1 and y1 + h1 > y2 and y2 + h2 > y1: #formula for collisions
        return True
    else:
        return False

def game_over_screen(screen, score, screen_width):
    screen.fill((0,0,0))
    font = py.font.Font(None, 50)
    Over = font.render("Game Over", True, (255,255,255))
    final_score = font.render(f"Your Final Score: {score}", True, (255,255,255))
    O_width = Over.get_width()
    O_height = Over.get_height()
    f_width = final_score.get_width()
    f_height = final_score.get_height()

    screen.blit(Over, (screen_width/2 - O_width/2, O_height))
    screen.blit(final_score, (screen_width/2 - f_width/2, 2 * f_height))

    py.display.update()
    py.time.wait(3000)
    py.quit()

    
def game(starting_direction):
    py.init()
    snake_obj = snake.Snake(400, 400, 50, 50, 2, starting_direction)
    apple_obj = apple.Apple(50, 50)
    score = py.font.Font(None, 80)

    screen_width = 800
    screen_height = screen_width 

    screen_dimensions = (screen_width, screen_height)
    screen = py.display.set_mode(screen_dimensions)

    clock = py.time.Clock()

    running = True

    while running:
        direction_changed = False
        game_score = len(snake_obj.body) - 2
        SCORE = score.render(f"{game_score}", True, (255, 255, 255))
        score_width = SCORE.get_width()
        score_height = SCORE.get_height()

        screen.fill((0,0,0))
        apple_obj.draw_board(screen)
        screen.blit(SCORE, (screen_width/2 - score_width/2, score_height))

        apple_obj.draw(screen)

        if not snake_obj.die(screen_width, screen_height):
            snake_obj.draw(screen)
            snake_obj.update()

        if snake_obj.die(screen_width, screen_height):
            running = False

        if collisions(snake_obj.body[0][0], snake_obj.body[0][1], snake_obj.width, snake_obj.height, apple_obj.x, apple_obj.y, apple_obj.width, apple_obj.height):
            game_score += 1
            snake_obj.grow()
            apple_obj.respawn(snake_obj)

        for event in py.event.get():
            if event.type == py.QUIT:
                running = False
                return

            if event.type == py.KEYDOWN and not direction_changed:
                direction_changed = True
                snake_obj.move(event.key)

        clock.tick(10)
        py.display.update()
    
    game_over_screen(screen, game_score, screen_width)


def game_start(): 
    py.init()

    font = py.font.Font(None, 45)
    directions = font.render("Move with W-A-S-D", True, (255,255,255))
    directions_2 = font.render("Press one of those keys to start", True, (255, 255, 255))

    dir_width = directions.get_width()
    dir_height = directions.get_height()

    dir2_width = directions_2.get_width()
    dir2_height = directions_2.get_height()

    starting_direction = py.K_w
    
    snake_obj = snake.Snake(400, 400, 50, 50, 2, starting_direction)
    apple_obj = apple.Apple(50, 50)

    screen_width = 800
    screen_height = screen_width 

    screen_dimensions = (screen_width, screen_height)
    screen = py.display.set_mode(screen_dimensions)

    runs = True
    while runs:
        screen.fill((0,0,0))
        apple_obj.draw_board(screen)
        snake_obj.draw(screen)
        apple_obj.draw(screen)
        screen.blit(directions, (screen_width/2 - dir_width/2, dir_height))
        screen.blit(directions_2, (screen_width/2 - dir2_width/2, 2 * dir2_height))

        for event in py.event.get():
            if event.type == py.QUIT:
                runs = False
                return
            if event.type == py.KEYDOWN:
                snake_obj.move(event.key)
                if event.key == py.K_w or event.key == py.K_s or event.key == py.K_a or event.key == py.K_d:
                    starting_direction = event.key
                    runs = False
                    game(starting_direction)
                    return
                
        py.display.update()

if __name__ == "__main__":
    game_start()


