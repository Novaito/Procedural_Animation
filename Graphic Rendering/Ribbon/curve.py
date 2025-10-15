import pygame
from positions import Position


def LinearCurve(positions, t, trigger=True):
    P0_x = (1 - t) * positions[0].x
    P0_y = (1 - t) * positions[0].y

    P1_x = t * positions[1].x
    P1_y = t * positions[1].y

    curve = (P0_x + P1_x, P0_y + P1_y)
    
    if trigger == False:
        return (int(curve[0]), int(curve[1]))

def QuadraticCurve(positions, t, curve_list):

    P0_x = pow((1-t), 2) * positions[0].x
    P0_y = pow((1-t), 2) * positions[0].y

    P1_x = 2 * (1-t) * t * positions[1].x
    P1_y = 2 * (1-t) * t * positions[1].y

    P2_x = t ** 2 * positions[2].x
    P2_y = t ** 2 * positions[2].y

    curve = (P0_x + P1_x + P2_x, P0_y + P1_y + P2_y)
    
    curve_list.append((int(curve[0]), int(curve[1])))

def CubicCurve(positions, t, screen, curve_list, quad_curve, quad_curve1, quad_curve2):
    P0_x = pow((1 - t), 3) * positions[0].x
    P0_y = pow((1 - t), 3) * positions[0].y

    P1_x = 3 * pow((1-t), 2) * t * positions[1].x
    P1_y = 3 * pow((1-t), 2) * t * positions[1].y

    P2_x = 3 * (1-t) * pow(t, 2) * positions[2].x
    P2_y = 3 * (1-t) * pow(t, 2) * positions[2].y

    P3_x = pow(t, 3) * positions[3].x
    P3_y = pow(t, 3) * positions[3].y

    curve = (P0_x + P1_x + P2_x + P3_x, P0_y + P1_y + P2_y + P3_y)

    fourth_line = [positions[0], positions[1], positions[2]]
    fifth_line = [positions[1], positions[2], positions[3]]
    sixth_line = [positions[0], positions[2], positions[3]]

    QuadraticCurve(fourth_line, t, quad_curve)
    QuadraticCurve(fifth_line, t, quad_curve1)
    QuadraticCurve(sixth_line, t, quad_curve2)

    curve_list.append((int(curve[0]), int(curve[1])))


def quadrupleCurve(positions, t, screen, curve_list, list_points):
    P0_x = pow((1-t), 4) * positions[0].x
    P0_y = pow((1-t), 4) * positions[0].y

    P1_x = 4 * pow((1-t), 3) * t * positions[1].x
    P1_y = 4 * pow((1-t), 3) * t * positions[1].y

    P2_x = 6 * pow((1-t), 2) * pow(t, 2) * positions[2].x
    P2_y = 6 * pow((1-t), 2) * pow(t, 2) * positions[2].y

    P3_x = 4 * (1-t) * pow(t, 3) * positions[3].x
    P3_y = 4 * (1-t) * pow(t, 3) * positions[3].y

    P4_x = pow(t, 4) * positions[4].x
    P4_y = pow(t, 4) * positions[4].y
    
    curve = (P0_x + P1_x + P2_x + P3_x + P4_x, P0_y + P1_y + P2_y + P3_y + P4_y)

    curve_list.append((int(curve[0]), int(curve[1])))
    list_points.append((int(curve[0]), int(curve[1])))