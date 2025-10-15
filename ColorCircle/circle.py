import pygame
import math

class Circle:

    def __init__(self, system, pos, nth, radius, t_init=0):
        self.x, self.y = pos[0], pos[1]
        self.systemOrigin = system.origin
        self.nth = nth
        self.t = t_init
        self.radius = radius
        self.dragList = [(self.x, self.y)]
    
    def draw(self, SCREEN, C_color, D_color, system, len_curve, drawCircle=True, drawDrag=True):
        dist = math.cos(self.t) * system.radius
        self.x = math.cos(self.t + self.nth) * dist + system.origin[0]
        self.y = math.sin(self.t + self.nth) * dist + system.origin[1]
        self.dragList.append((self.x, self.y))
        if len(self.dragList) > len_curve:
            self.dragList.pop(0)
        if drawDrag is True:
            pygame.draw.lines(SCREEN, D_color, False, self.dragList)
        if drawCircle is True:
            pygame.draw.rect(SCREEN, C_color, (self.x, self.y, 10, 10), )
            pygame.draw.rect(SCREEN, D_color, (self.x + 2, self.y + 2, 6, 6))
