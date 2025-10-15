
import pygame
import curve
from positions import Position


pygame.init()
WIDTH, HEIGHT = 1600, 850
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


class Spline:

    def __init__(self, list_positions):
        self.points = list_positions
        self.curvelist = []
    def draw(self):
        for ind in range(1, len(self.curvelist)):
            pygame.draw.line(SCREEN, (0, 0, 255), (self.curvelist[ind-1][0], self.curvelist[ind-1][1]), (self.curvelist[ind][0], self.curvelist[ind][1]), width=3)
        for i in range(1, len(self.points), 2):
            self.points[i].draw(SCREEN, 12, 2)
        self.points[i].draw(SCREEN, 6, 1)
        self.points[-1].draw(SCREEN, 12, 2)
        pygame.draw.line(SCREEN, (80, 80, 80), (self.points[0].x, self.points[0].y), (self.points[1].x, self.points[1].y))
        pygame.draw.line(SCREEN, (80, 80, 80), (self.points[3].x, self.points[3].y), (self.points[-1].x, self.points[-1].y))

    def Is_selecting_pt(self):
        mousePos = pygame.mouse.get_pos()
        for ind, point in enumerate(self.points):
            if (mousePos[0] >= point.x - 12 and mousePos[0] <= point.x + 12) and (mousePos[1] >= point.y - 12 and mousePos[1] <= point.y + 12) :
                point_selected = self.points[ind]
                point_selected.x, point_selected.y = mousePos[0], mousePos[1]



run = True

list_points = [Position(350, 650), Position(650, 650), Position(750, 400), Position(650, 150), Position(950, 150)]

curvelist = []
def updateCurb(list_points, curvelist):
    t = 0
    while t < 1:
        curve.quadrupleCurve(list_points, t, curvelist)
        if t > 1:
            break
        else:
            t += 0.005

spline = Spline(list_points)
spline.curvelist = curvelist

while run:
    clock.tick(140)
    SCREEN.fill((5, 5, 5))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            spline.Is_selecting_pt()

    updateCurb(spline.points, spline.curvelist)
    spline.draw()
    
    pygame.display.update()
