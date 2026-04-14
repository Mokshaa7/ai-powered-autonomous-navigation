import pygame
import numpy as np

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 20, 20
CELL_SIZE = WIDTH // COLS

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

class GridEnvironment:
    def __init__(self):
        self.grid = np.zeros((ROWS, COLS))
        self.start = (0, 0)
        self.goal = (19, 19)

    def add_obstacles(self, num=50):
        for _ in range(num):
            x = np.random.randint(0, ROWS)
            y = np.random.randint(0, COLS)
            self.grid[x][y] = 1

    def draw(self, screen, path=[]):
        for i in range(ROWS):
            for j in range(COLS):
                color = WHITE
                if self.grid[i][j] == 1:
                    color = BLACK
                if (i,j) == self.start:
                    color = GREEN
                if (i,j) == self.goal:
                    color = RED
                if (i,j) in path:
                    color = BLUE

                pygame.draw.rect(screen, color,
                    (j*CELL_SIZE, i*CELL_SIZE, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, BLACK,
                    (j*CELL_SIZE, i*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)