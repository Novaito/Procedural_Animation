import pygame

pygame.init()
font = pygame.font.Font('freesansbold.ttf', 16)


class Position:

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def draw(self, SCREEN, radius, width):
        pygame.draw.circle(SCREEN, (31, 82, 148), (self.x, self.y), radius)
        pygame.draw.circle(SCREEN, (152, 190, 212), (self.x, self.y), radius, width=width)
