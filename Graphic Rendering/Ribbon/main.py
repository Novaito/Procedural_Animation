import pygame
import random
import math
import curve as curve
from positions import Position

WIDTH, HEIGHT = 625, 750
pygame.init()
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()
FPS = 60


list_points = []
for i in range(5):
    list_points.append(Position(random.randint(0, WIDTH), random.randint(0, HEIGHT), 'P{}'.format(i)))

sum_xyTrack = [0,0]
for pos in list_points:
    sum_xyTrack[0] += pos.x
    sum_xyTrack[1] += pos.y
    
average_xyTrack = sum_xyTrack[0]//len(list_points), sum_xyTrack[1]//len(list_points)
midStart = Position(list_points[0].x + (list_points[1].x - list_points[0].x)//2, list_points[0].y + (list_points[1].y - list_points[0].y)//2, 'PmidStart')
average_xyTrack = Position(average_xyTrack[0], average_xyTrack[1], 'Pmiddle')
midEnd = Position(list_points[3].x + (list_points[-1].x - list_points[3].x)//2, list_points[3].y + (list_points[-1].y - list_points[3].y)//2, 'PmidEnd')


quadratic_curve = []
Quadratic_curvecurve1 = []
Quadratic_curvecurve2 =[]
Quadratic_curvecurve3 = []

cubic_curve = []
Cubiccurve1 = []
Cuviccurve2 = []
Cuibccurve3 = []


# Grad Bleu -> Rose : (28, 28, 219) -> (236, 28, 219)
# Grad Cyan -> Bleu foncé : (44, 243, 239) -> (44, 44, 243)

print(math.sqrt(pow(midEnd.x - midStart.y, 2) + pow(midEnd.y - midStart.y, 2)))
run = True
t = 0

curbColorStart = 28
curbColorEnd = 236

while run:
    SCREEN.fill((10, 10, 10))
    CLOCK.tick(FPS)

    #Gradient Drawing
    Color0 = (1-t) * curbColorStart
    Color1 = t * curbColorEnd
    color = Color0 + Color1
    if color > 255:
        color = 255

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if t > 1 and pygame.mouse.get_pressed():
                t = 0
                cubic_curve.clear()
                Cubiccurve1.clear()
                Cuviccurve2.clear()
                Cuibccurve3.clear()
                quadratic_curve.clear()
    if t <= 1:
        curve.CubicCurve(list_points, t, SCREEN, cubic_curve, Cubiccurve1, Cuviccurve2, Cuibccurve3)
        curve.QuadraticCurve([midStart, average_xyTrack, midEnd], t, quadratic_curve)
    if len(cubic_curve) > 2:
        if math.sqrt(pow(midEnd.x - midStart.y, 2) + pow(midEnd.y - midStart.y, 2)) < 200:
            for i in range(0, len(cubic_curve), 4):
                maxlenght = [0, 0]
                if cubic_curve[i][0] - quadratic_curve[i][0] < 0:
                    pygame.draw.line(SCREEN, (28, 28, 219), cubic_curve[i], quadratic_curve[i], 1)
        elif math.sqrt(pow(midEnd.x - midStart.y, 2) + pow(midEnd.y - midStart.y, 2)) > 550:
            for i in range(0, len(cubic_curve), 1):
                    pygame.draw.line(SCREEN, (28, 28, 219), cubic_curve[i], quadratic_curve[i], 1)
        else:
            for i in range(0, len(cubic_curve), 2):
                pygame.draw.line(SCREEN, (28, 28, 219), cubic_curve[i], quadratic_curve[i], 1)
        pygame.draw.lines(SCREEN, (color, 28, 219), False, cubic_curve, 2)
        pygame.draw.lines(SCREEN, (color, 28, 219), False, quadratic_curve, 2)

    t += 0.0055
    pygame.display.update()


cubic_curve.clear()
Cubiccurve1.clear()
Cuviccurve2.clear()
Cuibccurve3.clear()
    