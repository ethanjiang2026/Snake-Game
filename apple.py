import pygame as py
import random

class Apple: 
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.posible = []

        for i in range(0, 800):
            if i % 50 == 0:
                self.posible.append(i)

        self.x = random.choice(self.posible)
        self.y = random.choice(self.posible)
        self.score = 0
        self.pos = self.x, self.y

    def draw(self, screen):
        py.draw.rect(screen, (255,0,0), (self.x, self.y, self.width, self.height))
            #print(self.final_x, self.final_y)

    def respawn(self, snake):
        self.x = random.choice(self.posible)
        self.y = random.choice(self.posible)
        while self.pos in snake.body:
            self.x = random.choice(self.posible)
            self.y = random.choice(self.posible)
            self.pos = self.x, self.y

        
    def draw_board(self, screen):
        sX = 0
        sY = 0

        for i in range(16):
            for j in range(16):
                if i % 2 == 0:
                    if j % 2 == 0:
                        py.draw.rect(screen, (123, 209, 90), (sX, sY, 50, 50))
                        sX += 50
                    else:
                        py.draw.rect(screen, (77, 143, 51), (sX, sY, 50, 50))
                        sX += 50

                else:
                    if j % 2 == 1:
                        py.draw.rect(screen, (123, 209, 90), (sX, sY, 50, 50))
                        sX += 50
                    else:
                        py.draw.rect(screen, (77, 143, 51), (sX, sY, 50, 50))
                        sX += 50

            sY += 50
            sX = 0

    

def test():
    py.init()
    screen_width = 800
    screen_height = screen_width 

    apples = Apple(50, 50, 4)

    screen_dimensions = (screen_width, screen_height)
    screen = py.display.set_mode(screen_dimensions)

    clock = py.time.Clock()

    running = True

    while running:
        screen.fill((0,0,0))

        apples.draw_board(screen)
        apples.draw(screen)

        for event in py.event.get():
            if event.type == py.QUIT:
                running = False

        clock.tick(10)
        py.display.update()
    
    py.quit()

if __name__ == "__main__":
    test()