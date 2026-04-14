import pygame
from simulation.environment import GridEnvironment
from src.path_planning import astar

pygame.init()
screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Autonomous Navigation")

env = GridEnvironment()
env.add_obstacles()

path = astar(env.grid, env.start, env.goal)

running = True
while running:
    screen.fill((255,255,255))

    env.draw(screen, path)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()