import pygame, math, anchor as achr, numpy as np, random
from scipy.interpolate import CubicSpline
import pygame.gfxdraw



class Fish:
    def __init__(self, x, y, list_radius, velocity, offset, color, n) -> None:
        self.n = n
        self.x = x
        self.y = y
        self.list_radius = list_radius
        self.velocity = velocity
        self.body_offset = offset
        self.color = color
        self.anchors = []
    
    def make_body_anchors(self) -> None:
        for i in range(len(self.list_radius)):
            self.anchors.append(achr.Anchor(self.x - (i * self.body_offset * math.cos(0)), self.y  - (i * self.body_offset * math.sin(0)), self.list_radius[i]))
    
    def draw_skeleton(self) -> None:
        for j in range(len(self.anchors) - 1):
            pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[j].leftSidePos, self.anchors[j+1].leftSidePos))
            pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[j].rightSidePos, self.anchors[j+1].rightSidePos))
    
    def get_distance(self, anch1, anch2) -> float:
        return math.sqrt((anch2.x - anch1.x) ** 2 + (anch2.y - anch1.y) ** 2)

    def get_points_to_spline(self, list_points) -> tuple:
        return [point[0] for point in list_points], [point[1] for point in list_points]

    def update_head_vector(self) -> None:
        self.anchors[0].x = self.anchors[1].x + (self.velocity + self.body_offset) * math.cos(self.anchors[0].pointerAngle)
        self.anchors[0].y = self.anchors[1].y + (self.velocity + self.body_offset) * math.sin(self.anchors[0].pointerAngle)
        self.anchors[0].leftSidePos = [self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle - TAU/8), self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle - TAU/8)]
        self.anchors[0].rightSidePos = [self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle + TAU/8), self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle + TAU/8)]

    def generate_spline_points(self, x_points, y_points) -> list:
        cs_x = CubicSpline(range(len(x_points)), x_points)
        cs_y = CubicSpline(range(len(y_points)), y_points)
        return [(int(cs_x(t)), int(cs_y(t))) for t in np.linspace(0, len(x_points) - 1, num=30)]
    
    def get_curved_body(self) -> float:
        sum = 0
        for i in range(len(self.anchors) - 1):
            sum += self.anchors[i+1].pointerAngle - self.anchors[i].pointerAngle
        return (sum * (TAU * i**2)) / 100
    
    def make_dorsal_fin(self, anchors, curve_percent) -> list:
        if curve_percent < 0:
            if curve_percent < -1:
                curve_percent = 1
            return [
                anchors[0].x,
                anchors[1].x - (7 * curve_percent * math.cos(anchors[1].pointerAngle + TAU/4)),
                anchors[2].x,
                anchors[2].x,
                anchors[1].x,
                anchors[0].x
            ],     [
                anchors[0].y,
                anchors[1].y + (4 * curve_percent * math.sin(anchors[1].pointerAngle + TAU/4)),
                anchors[2].y,
                anchors[2].y,
                anchors[1].y,
                anchors[0].y
            ]
        elif curve_percent > 0:
            if curve_percent > 1:
                curve_percent = 1
            return [
                anchors[0].x,
                anchors[1].x - (7 * curve_percent * math.cos(anchors[1].pointerAngle - TAU/4)),
                anchors[2].x,
                anchors[2].x,
                anchors[1].x,
                anchors[0].x
            ],     [
                anchors[0].y,
                anchors[1].y + (4 * curve_percent * math.sin(anchors[1].pointerAngle - TAU/4)),
                anchors[2].y,
                anchors[2].y,
                anchors[1].y,
                anchors[0].y
            ]
        else:
            return [
                anchors[0].x,
                anchors[1].x,
                anchors[2].x,
                anchors[2].x,
                anchors[1].x,
                anchors[0].x
            ],     [
                anchors[0].y,
                anchors[1].y,
                anchors[2].y,
                anchors[2].y,
                anchors[1].y,
                anchors[0].y
            ]
    
    def make_tail_fin(self, curve_percent):
        tail = self.anchors[-1]
        if curve_percent < 0:
            if curve_percent < -1:
                curve_percent = 1
            return [
                tail.x + (40 * math.cos(tail.pointerAngle)),
                tail.x - (12 * math.cos(tail.pointerAngle)),
                tail.x - (27 * math.cos(tail.pointerAngle)),
                tail.x - (27 * math.cos(tail.pointerAngle - (TAU/8) * curve_percent)),
                tail.x - (12 * math.cos(tail.pointerAngle - (TAU/8) * curve_percent)),
                tail.x + (40 * math.cos(tail.pointerAngle))
            ],     [
                tail.y + (40 * math.sin(tail.pointerAngle)),
                tail.y - (12 * math.sin(tail.pointerAngle)),
                tail.y - (27 * math.sin(tail.pointerAngle)),
                tail.y - (27 * math.sin(tail.pointerAngle - (TAU/8) * curve_percent)),
                tail.y - (12 * math.sin(tail.pointerAngle - (TAU/8) * curve_percent)),
                tail.y + (40 * math.sin(tail.pointerAngle)),
            ]
        elif curve_percent > 0:
            if curve_percent > 1:
                curve_percent = 1
            return [
                tail.x + (40 * math.cos(tail.pointerAngle)),
                tail.x - (12 * math.cos(tail.pointerAngle)),
                tail.x - (27 * math.cos(tail.pointerAngle)),
                tail.x - (27 * math.cos(tail.pointerAngle + (TAU/8) * curve_percent)),
                tail.x - (12 * math.cos(tail.pointerAngle + (TAU/8) * curve_percent)),
                tail.x + (40 * math.cos(tail.pointerAngle))
            ],     [
                tail.y + (40 * math.sin(tail.pointerAngle)),
                tail.y - (12 * math.sin(tail.pointerAngle)),
                tail.y - (27 * math.sin(tail.pointerAngle)),
                tail.y - (27 * math.sin(tail.pointerAngle + (TAU/8) * curve_percent)),
                tail.y - (12 * math.sin(tail.pointerAngle + (TAU/8) * curve_percent)),
                tail.y + (40 * math.sin(tail.pointerAngle))
            ]
        else:
            return [
                tail.x - (27 * math.cos(tail.pointerAngle)),
                tail.x - (27 * math.cos(tail.pointerAngle))
            ], [
                tail.y - (27 * math.sin(tail.pointerAngle)),
                tail.y - (27 * math.sin(tail.pointerAngle))
            ]

    def make_combined_points(self) -> list:
        left_x_points = []
        left_y_points = []
        left_x_points.append(self.anchors[0].x + (self.anchors[0].radius + 3) * math.cos(self.anchors[0].pointerAngle))
        left_x_points.append(self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle - TAU/8))
        left_x_points.append(self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle - TAU/4))
        left_y_points.append(self.anchors[0].y + (self.anchors[0].radius + 3) * math.sin(self.anchors[0].pointerAngle))
        left_y_points.append(self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle - TAU/8))
        left_y_points.append(self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle - TAU/4))
        
        right_x_points = []
        right_y_points = []
        right_x_points.append(self.anchors[0].x + (self.anchors[0].radius + 3) * math.cos(self.anchors[0].pointerAngle))
        right_x_points.append(self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle + TAU/8))
        right_x_points.append(self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle + TAU/4))
        right_y_points.append(self.anchors[0].y + (self.anchors[0].radius + 3) * math.sin(self.anchors[0].pointerAngle))
        right_y_points.append(self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle + TAU/8))
        right_y_points.append(self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle + TAU/4))

        for anchor in self.anchors[1:]:
            left_x_points.append(anchor.leftSidePos[0])
            left_y_points.append(anchor.leftSidePos[1])
            right_x_points.append(anchor.rightSidePos[0])
            right_y_points.append(anchor.rightSidePos[1])

        left_x_points.append(self.anchors[-1].x + self.anchors[-1].radius * math.cos(-self.anchors[-1].pointerAngle))
        left_y_points.append(self.anchors[-1].y + self.anchors[-1].radius * math.sin(-self.anchors[-1].pointerAngle))
        right_x_points.append(self.anchors[-1].x + self.anchors[-1].radius * math.cos(-self.anchors[-1].pointerAngle))
        right_y_points.append(self.anchors[-1].y + self.anchors[-1].radius * math.sin(-self.anchors[-1].pointerAngle))
        
        dorsal_x_points, dorsal_y_points = self.make_dorsal_fin([self.anchors[1], self.anchors[2], self.anchors[3]], self.get_curved_body())
        tail_x_points, tail_y_points = self.make_tail_fin(self.get_curved_body())
        left_spline_points = self.generate_spline_points(left_x_points, left_y_points)
        right_spline_points = self.generate_spline_points(right_x_points, right_y_points)
        dorsal_points = self.generate_spline_points(dorsal_x_points, dorsal_y_points)
        tail_points = self.generate_spline_points(tail_x_points, tail_y_points)
        combined_points = left_spline_points + right_spline_points[::-1]
        return combined_points, dorsal_points, tail_points[3:-3]

    def draw_fish(self, surface, point_lerp):
        combined_points = self.make_combined_points()

        back_left_fin = pygame.Surface((22, 10), pygame.SRCALPHA)
        pygame.draw.ellipse(back_left_fin, self.color[0], back_left_fin.get_rect())
        back_left_fin = pygame.transform.rotate(back_left_fin, math.degrees(-math.atan2(point_lerp[1] - self.anchors[-3].leftSidePos[1], point_lerp[0] - self.anchors[-3].leftSidePos[0]) - TAU/8))
        back_left_fin_rect = back_left_fin.get_rect(center=(int(self.anchors[-3].leftSidePos[0]), int(self.anchors[-3].leftSidePos[1])))
        SCREEN.blit(back_left_fin, back_left_fin_rect.topleft)

        back_right_fin = pygame.Surface((22, 8), pygame.SRCALPHA)
        pygame.draw.ellipse(back_right_fin, self.color[0], back_right_fin.get_rect())
        back_right_fin = pygame.transform.rotate(back_right_fin, math.degrees(-math.atan2(point_lerp[1] - self.anchors[-3].rightSidePos[1], point_lerp[0] - self.anchors[-3].rightSidePos[0]) + TAU/8))
        back_right_fin_rect = back_right_fin.get_rect(center=(int(self.anchors[-3].rightSidePos[0]), int(self.anchors[-3].rightSidePos[1])))
        SCREEN.blit(back_right_fin, back_right_fin_rect.topleft)

        front_left_fin = pygame.Surface((27, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(front_left_fin, self.color[0], front_left_fin.get_rect())
        front_left_fin = pygame.transform.rotate(front_left_fin, math.degrees(-math.atan2(point_lerp[1] - self.anchors[2].leftSidePos[1], point_lerp[0] - self.anchors[2].leftSidePos[0]) - TAU/8))
        front_left_fin_rect = front_left_fin.get_rect(center=(int(self.anchors[2].leftSidePos[0] + 7 * math.cos(self.anchors[2].pointerAngle)), int(self.anchors[2].leftSidePos[1] + 7 * math.sin(self.anchors[2].pointerAngle))))
        SCREEN.blit(front_left_fin, front_left_fin_rect.topleft)

        front_right_fin = pygame.Surface((27, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(front_right_fin, self.color[0], front_right_fin.get_rect())
        front_right_fin = pygame.transform.rotate(front_right_fin, math.degrees(-math.atan2(point_lerp[1] - self.anchors[2].rightSidePos[1], point_lerp[0] - self.anchors[2].rightSidePos[0]) + TAU/8))
        front_right_fin_rect = front_right_fin.get_rect(center=(int(self.anchors[2].rightSidePos[0] + 7 * math.cos(self.anchors[2].pointerAngle)), int(self.anchors[2].rightSidePos[1] + 7 * math.sin(self.anchors[2].pointerAngle))))
        SCREEN.blit(front_right_fin, front_right_fin_rect.topleft)

        pygame.draw.polygon(surface, self.color[0], combined_points[2])
        pygame.draw.lines(surface, self.color[2], False, combined_points[2], 2)
        pygame.draw.polygon(surface, self.color[1], combined_points[0])
        pygame.draw.polygon(surface, self.color[0], combined_points[1])
        pygame.draw.lines(surface, self.color[2], True, combined_points[0], 2)
        pygame.draw.lines(surface, self.color[2], True, combined_points[1], 2)
        pygame.gfxdraw.filled_circle(SCREEN, int(self.anchors[0].x + (self.anchors[0].radius - 3) * math.cos(self.anchors[0].pointerAngle - TAU/8)), int(self.anchors[0].y + (self.anchors[0].radius - 3) * math.sin(self.anchors[0].pointerAngle - TAU/8)), 2, (240, 240, 240))
        pygame.gfxdraw.filled_circle(SCREEN, int(self.anchors[0].x + (self.anchors[0].radius - 3) * math.cos(self.anchors[0].pointerAngle + TAU/8)), int(self.anchors[0].y + (self.anchors[0].radius - 3) * math.sin(self.anchors[0].pointerAngle + TAU/8)), 2, (240, 240, 240))

    def move_fish(self, point_lerp) -> None:
        self.update_head_vector()
        for i in range(len(self.anchors) - 1):
            if self.get_distance(self.anchors[i], self.anchors[i+1]) > self.body_offset:
                self.anchors[i+1].pointerAngle = math.atan2(self.anchors[i].y - self.anchors[i+1].y, self.anchors[i].x - self.anchors[i+1].x)
                self.anchors[i+1].x += self.velocity * math.cos(self.anchors[i+1].pointerAngle)
                self.anchors[i+1].y += self.velocity * math.sin(self.anchors[i+1].pointerAngle)
                self.anchors[i+1].leftSidePos = [int(self.anchors[i+1].x + self.anchors[i+1].radius * math.cos(self.anchors[i+1].pointerAngle - TAU/8)), int(self.anchors[i+1].y + self.anchors[i+1].radius * math.sin(self.anchors[i+1].pointerAngle - TAU/8))]
                self.anchors[i+1].rightSidePos = [int(self.anchors[i+1].x + self.anchors[i+1].radius * math.cos(self.anchors[i+1].pointerAngle + TAU/8)), int(self.anchors[i+1].y + self.anchors[i+1].radius * math.sin(self.anchors[i+1].pointerAngle + TAU/8))]
        self.draw_fish(SCREEN, point_lerp)

class Shoal:
    def __init__(self, center, area_radius, pointerAngle) -> None:
        self.center = center
        self.area_radius = area_radius
        self.area_pointerAngle = pointerAngle
        self.all_color = [
            ((122, 255, 173), (0, 168, 93), (204, 255, 224)),
            ((143, 244, 247), (54, 158, 255), (207, 250, 252)),
            ((255, 160, 159), (212, 0, 56), (255, 205, 204))
        ]
        self.fishes = []
        self.segment_lerp = []
        self.point_lerping = []
        self.dt = 0

    def is_close(self, new_fish):
        for f in self.fishes[:-1]:
            if math.sqrt((f.x - new_fish.x)**2 + (f.y - new_fish.y)**2) < 43:
                self.fishes.pop(-1)
                return True
    
    def make_shoal(self, nFish, list_radius, velocity, offset) -> None:
        for i in range(nFish):
            color = self.all_color[random.randint(0, len(self.all_color)-1)]
            new_fish = Fish(int(self.center[0] + random.randint(0, self.area_radius) * math.cos(random.uniform(-1, 1))), int(self.center[1] + random.randint(0, self.area_radius) * math.sin(random.uniform(-1, 1))), list_radius, velocity, offset, color, i)
            new_fish.make_body_anchors()
            new_fish.anchors[0].pointerAngle = self.area_pointerAngle
            self.fishes.append(new_fish)
            if len(self.fishes) > 0:
                while self.is_close(new_fish):
                    new_fish = Fish(int(self.center[0] + random.randint(0, self.area_radius) * math.cos(random.uniform(-1, 1))), int(self.center[1] + random.randint(0, self.area_radius) * math.sin(random.uniform(-1, 1))), list_radius, velocity, offset, color, i)
                    new_fish.make_body_anchors()
                    new_fish.anchors[0].pointerAngle = self.area_pointerAngle
                    self.fishes.append(new_fish)
        
        p0_angle = random.uniform(self.area_pointerAngle - TAU/3, self.area_pointerAngle + TAU/3)
        p1_angle = random.uniform(self.area_pointerAngle - TAU/3, self.area_pointerAngle + TAU/3)
        self.segment_lerp = [ 
            [int(self.center[0] + (400 * math.cos(p0_angle))), int(self.center[1] + (400 * math.sin(p0_angle)))],
            [int(self.center[0] + (800 * math.cos(p1_angle))), int(self.center[1] + (800 * math.sin(p1_angle)))]
        ]

    def lerp(self, p0,p1):
        x = p0[0] * (1 - self.dt) + p1[0] * self.dt
        y = p0[1] * (1 - self.dt) + p1[1] * self.dt
        return x, y
    
    def move_shoal(self):
        self.dt += 0.01
        if self.dt > 1:
            self.dt = 0.01
            last_angle = math.atan2(self.point_lerping[1] - self.center[1], self.point_lerping[0] - self.center[0])
            p0 = [int(self.segment_lerp[1][0] + (400 * math.cos(last_angle))), int(self.segment_lerp[1][1] + (400 * math.sin(last_angle)))]
            p1_angle = random.uniform(last_angle - TAU/3, last_angle + TAU/3)
            p1 = [int(self.center[0] + (800 * math.cos(p1_angle))), int(self.center[1] + (800 * math.sin(p1_angle)))]
            self.segment_lerp = [p0, p1]
        self.point_lerping = self.lerp(self.segment_lerp[0], self.segment_lerp[1])
        self.area_pointerAngle = math.atan2(self.point_lerping[1] - self.center[1], self.point_lerping[0] - self.center[0])
        self.center[0] += 7 * math.cos(self.area_pointerAngle)
        self.center[1] += 7 * math.sin(self.area_pointerAngle)
        for fish in self.fishes:
            fish.anchors[0].pointerAngle = self.area_pointerAngle
            fish.move_fish(self.point_lerping)

def main():
    pygame.init()
    global WIDTH, HEIGHT, SCREEN, TAU
    WIDTH, HEIGHT = 1920, 1090
    SCREEN =pygame.display.set_mode((WIDTH, HEIGHT))
    CLOCK = pygame.time.Clock()
    TAU = math.pi*2
    RUN = True

    adult_offset = 13
    adults_radius = [14, 19, 15, 10, 7, 5, 3]
    shoal1 = Shoal([500, 500], 140, 0)
    shoal2 = Shoal([800, 900], 300, -TAU/3)
    shoal3 = Shoal([200, 300], 50, TAU/8)
    shoal4 = Shoal([400, 20], 25, TAU/5)
    shoal1.make_shoal(7, adults_radius, 7, adult_offset)
    shoal2.make_shoal(13, adults_radius, 7, adult_offset)
    shoal3.make_shoal(2, adults_radius, 7, adult_offset)
    shoal4.make_shoal(1, adults_radius, 7, adult_offset)

    while RUN:
        CLOCK.tick(150)
        SCREEN.fill((30, 30, 30))

        shoal1.move_shoal()
        shoal2.move_shoal()
        shoal3.move_shoal()
        shoal4.move_shoal()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    RUN = False
        
        pygame.display.update()


if __name__ == "__main__":
    main()