import pygame, math
import circle, pointsystem

pygame.init()
WIDTH, HEIGHT = 750, 750
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()
TAU = math.pi*2
T = 0.035
run = True


def generateSystem(n_dots, pos_init, radius_system, radius_point, t=[0, 0]):

    system1 = pointsystem.PointSystem(n_dots[0], pos_init, radius_system[0])
    system1_dots = []
    for i in range(system1.dotCount):
        dot_i = i / system1.dotCount
        angle_radian = dot_i * TAU
        dot_pos = [system1.origin[0] + system1.radius * math.cos(angle_radian), system1.origin[1] + system1.radius * math.sin(angle_radian)]
        system1_dots.append(circle.Circle(system1, dot_pos, angle_radian, radius_point[0], t_init=t[0]))

    dots_systems = []
    for dot in system1_dots:
        system = pointsystem.PointSystem(n_dots[1], (dot.x, dot.y), radius_system[1])
        dots = []
        for j in range(system.dotCount):
            dot_j = j / system.dotCount
            angle_radian = dot_j * TAU
            dot_pos = [system.origin[0] + system.radius * math.cos(angle_radian), system.origin[1] + system.radius * math.sin(angle_radian)]
            dots.append(circle.Circle(system, dot_pos, angle_radian, radius_point[1], t_init=t[1]))
        dots_systems.append((system, dots))
    
    return system1, system1_dots, dots_systems




def hsv_to_rgb(t, s, v):
    """
    Convertie une valeur hsv vers une valeur rgb
    :param t: temps
    :param s: saturation
    :param v: brightness
    :return: rgb
    """
    ti = int((t / 60) % 6)
    f = t / 60 - ti
    l = v * (1 - s)
    m = v * (1 - f * s)
    n = v *(1 - (1 - f) * s)

    results = [
        (v, n, l),
        (m, v, l),
        (l, v, n),
        (l, m, v),
        (n, l, v),
        (v, l, m),
    ]
    return results[ti]

def convert_rgb(rgb):
    return (int(255 * rgb[0]), int(255 * rgb[1]), int(255 * rgb[2]))


sys1 = generateSystem([8, 48], (WIDTH//2, HEIGHT//2), [150, 50], [2, 2], [0, 0.75])
sys2 = generateSystem([24, 72], (WIDTH//2, HEIGHT//2), [250, 15], [2, 25])

D_Colordegree = 0
C_Colordegree = 180
t_degree = 1.5
run = True

while run:
    CLOCK.tick(60)
    SCREEN.fill((15, 15, 15))
    
    sys1[0].draw(SCREEN, T, sys1[1], C_Colordegree, D_Colordegree, 13, False, False)
    for index, system in enumerate(sys1[2]):
        system[0].origin = sys1[1][index].x, sys1[1][index].y
        system[0].draw(SCREEN, T, system[1], convert_rgb(hsv_to_rgb(C_Colordegree, 0.9, 1)), convert_rgb(hsv_to_rgb(D_Colordegree, 0.9, 1)), 13, False, True)
    
    sys2[0].draw(SCREEN, T, sys2[1], C_Colordegree, D_Colordegree, 13, False, False)
    for index2, system2 in enumerate(sys2[2]):
        system2[0].origin = sys2[1][index].x, sys2[1][index2].y
        sys2[0].draw(SCREEN, T, system2[1], convert_rgb(hsv_to_rgb(C_Colordegree, 0.9, 1)), convert_rgb(hsv_to_rgb(D_Colordegree, 0.9, 1)), 40, False, True)
    """
    system1.draw(SCREEN, T, system1_dots, (250, 0, 0), 13, False, False)
    for index, system in enumerate(dots_systems):
        system[0].origin = (system1_dots[index].x ,system1_dots[index].y)
        system[0].draw(SCREEN, T, system[1], convert_rgb(hsv_to_rgb(Colordegree, 0.9, 1)), 13, False, True)  # system -> list all of dots turning around i
    """

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
             pygame.quit()
             run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                run = False
    
    if D_Colordegree >= 360 - t_degree:
        D_Colordegree = 0
    if C_Colordegree >= 360 - t_degree:
        C_Colordegree = 0
    D_Colordegree += t_degree
    C_Colordegree += t_degree

        
    pygame.display.update()