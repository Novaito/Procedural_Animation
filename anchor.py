import math, pygame
import pygame.gfxdraw

class Anchor:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.pointerAngle = 0
        self.cos = math.cos(self.pointerAngle)
        self.sin = math.sin(self.pointerAngle)
        self.leftSide = 7*(math.pi*2)/8
        self.rightSide = (math.pi*2)/8
        self.leftSidePos = [self.x + self.radius * math.cos(self.leftSide), self.y + self.radius * math.sin(self.leftSide)]
        self.rightSidePos = [self.x + self.radius * math.cos(self.rightSide), self.y + self.radius * math.sin(self.rightSide)]
    
    def draw(self, SCREEN, color):
        pygame.gfxdraw.aacircle(SCREEN, int(self.x), int(self.y), self.radius, color)