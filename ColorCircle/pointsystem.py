import pygame

class PointSystem:

    def __init__(self, n, origin, radius):
        self.origin = origin
        self.radius = radius
        self.dotCount = n
    
    def draw(self, SCREEN, T, list_points, C_color , D_color, len_curve, drawC, drawD):
        #pygame.draw.circle(SCREEN, (255, 255, 255), self.origin, 1)
        for point in list_points:
            point.t += T
            point.draw(SCREEN, C_color, D_color, self, len_curve, drawCircle=drawC, drawDrag=drawD)