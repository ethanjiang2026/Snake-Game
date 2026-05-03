import pygame as py

class Snake:
    def __init__(self, x, y, width, height, body_length, starting_direction):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.body = [(x,y)]
        self.body_length = body_length
        for i in range(1, body_length):
            self.body.append((x, y + i * height)) #x stay the same, but y increases

        if starting_direction == py.K_w:
            self.direction = (0, -1)

        elif starting_direction == py.K_s:
            self.direction = (0, 1)

        elif starting_direction == py.K_d:
            self.direction = (1,0)

        elif starting_direction == py.K_a:
            self.direction = (-1,0)

    def draw(self, screen):
        for i in self.body:
            py.draw.rect(screen, (0, 0, 255), (i[0], i[1], self.width, self.height))
            
    def move(self, keys):
        if keys == py.K_w and self.direction != (0, 1):
            self.direction = (0, -1)

        elif keys == py.K_s and self.direction != (0, -1):
            self.direction = (0, 1)

        elif keys == py.K_d and self.direction != (-1,0):
            self.direction = (1,0)

        elif keys == py.K_a and self.direction != (1,0):
            self.direction = (-1,0)

    def update(self):
        head_x, head_y = self.body[0]
        new = (head_x + self.direction[0] * self.width, head_y + self.direction[1] * self.height)
        self.body = [new] + self.body[:-1] 

    def grow(self):
        self.body.append(self.body[-1])

    def die(self, screen_width, screen_height):
        head= self.body[0]
        if (head[0] <= 0 - self.width) or (head[0] >= screen_width + self.width) or (head[1] <= 0 - self.height) or (head[1] >= screen_height + self.height):
            return True
        if head in self.body[1:]:
            return True
        
        else:
            return False

def test():
    py.init()
    screen_width = 800
    screen_height = screen_width 

    screen_dimensions = (screen_width, screen_height)
    screen = py.display.set_mode(screen_dimensions)

    snake = Snake(400,400,50,50,4, py.K_w)

    clock = py.time.Clock()

    running = True

    while running:
        keys = py.key.get_pressed()
        screen.fill((0,0,0))

        if not snake.die(screen_width, screen_height):
            snake.draw(screen)
            snake.update()

        if snake.die(screen_width, screen_height):
            running = False

        for event in py.event.get():
            if event.type == py.QUIT:
                running = False

            if event.type == py.KEYDOWN:
                snake.move(event.key)



        clock.tick(10)
        py.display.update()
    
    py.quit()

if __name__ == "__main__":
    test()


