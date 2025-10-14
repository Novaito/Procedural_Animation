import pygame, math
import pygame.gfxdraw

pygame.init()
WIDTH, HEIGHT = 1700, 800
SCREEN =pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()
TAU = math.pi*2

class Anchor:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.pointerAngle = 0
        self.leftSide = 3*TAU/4
        self.rightSide = TAU/4
        self.leftSidePos = [self.x + self.radius * math.cos(self.leftSide), self.y + self.radius * math.sin(self.leftSide)]
        self.rightSidePos = [self.x + self.radius * math.cos(self.rightSide), self.y + self.radius * math.sin(self.rightSide)]
    
    def draw_filled_bezier(self, surface, points, steps, color):
        for i in range(steps):
            offset = i / steps * 100
            if i > 2:
                stepPoints = [
                    (points[0][0], points[0][1]),
                    (points[1][0] - (offset * math.cos(self.pointerAngle)), points[1][1] - (offset * math.sin(self.pointerAngle))),
                    (points[2][0], points[2][1])
                ]
                pygame.gfxdraw.bezier(surface, stepPoints, 50, color)
            else:
                stepPoints = [
                    (points[0][0] + (i * math.cos(self.pointerAngle)), points[0][1] + (i * math.sin(self.pointerAngle))),
                    (points[1][0] - (i * math.cos(self.pointerAngle)), points[1][1] - (i * math.sin(self.pointerAngle))),
                    (points[2][0] + (i * math.cos(self.pointerAngle)), points[2][1] + (i * math.sin(self.pointerAngle)))
                ]
                pygame.gfxdraw.bezier(surface, stepPoints, 50, (173, 235, 173))
    
    def draw_head(self):
        self.draw_filled_bezier(SCREEN, (self.leftSidePos, [self.x + (self.radius + 50) * math.cos(self.pointerAngle), self.y + (self.radius + 50) * math.sin(self.pointerAngle)], self.rightSidePos), 100, (30, 123, 30))
        pygame.gfxdraw.filled_circle(SCREEN, int(self.x + (self.radius/2) * math.cos(self.pointerAngle + TAU/5)), int(self.y + (self.radius/2) * math.sin(self.pointerAngle + TAU/5)), 3, (200, 200, 200))
        pygame.gfxdraw.filled_circle(SCREEN, int(self.x + (self.radius/2) * math.cos(self.pointerAngle - TAU/5)), int(self.y + (self.radius/2) * math.sin(self.pointerAngle - TAU/5)), 3, (200, 200, 200))

class Body:
    def __init__(self, xInit, yInit, list_radius, velocity, nAnchor, dConstraint):
        self.x = xInit
        self.y = yInit
        self.list_radius = list_radius
        self.velocity = velocity
        self.dConstraint = dConstraint
        self.nAnchor = nAnchor
        self.anchors = []
    
    def create_body(self):
        self.anchors.append(Anchor(self.x, self.y, self.list_radius[0]))
        for i in range(self.nAnchor - 1):
            self.anchors.append(Anchor(self.anchors[i].x - (self.dConstraint * math.cos(0)), self.anchors[i].y - (self.dConstraint * math.sin(0)), self.list_radius[i]))

    def get_distance(self, a1, a2):
        return math.sqrt(pow(a2.x - a1.x, 2) + pow(a2.y - a1.y, 2))

    def display_skin(self):
        for i in range(self.nAnchor - 1, 0, -1):
            left_polygon = [self.anchors[i].leftSidePos, self.anchors[i-1].leftSidePos, self.anchors[i-1].rightSidePos, self.anchors[i].rightSidePos]
            pygame.draw.polygon(SCREEN, (30, 123, 30), left_polygon)
            pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[i].leftSidePos, self.anchors[i-1].leftSidePos))
            pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[i].rightSidePos, self.anchors[i-1].rightSidePos))
            if i == self.nAnchor - 1:
                tail_tip_left = [self.anchors[i].x + self.anchors[i].radius * math.cos(self.anchors[i].pointerAngle + TAU/2),
                                self.anchors[i].y + self.anchors[i].radius * math.sin(self.anchors[i].pointerAngle + TAU/2)]
                tail_tip_right = [self.anchors[i].x + self.anchors[i].radius * math.cos(self.anchors[i].pointerAngle + TAU/2),
                                self.anchors[i].y + self.anchors[i].radius * math.sin(self.anchors[i].pointerAngle + TAU/2)]
                tail_polygon = [self.anchors[i].leftSidePos, tail_tip_left, tail_tip_right, self.anchors[i].rightSidePos]
                pygame.draw.polygon(SCREEN, (30, 123, 30), tail_polygon)
                pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[i].leftSidePos, (self.anchors[i].x + self.anchors[i].radius * math.cos(self.anchors[i].pointerAngle + TAU/2), self.anchors[i].y + self.anchors[i].radius * math.sin(self.anchors[i].pointerAngle + TAU/2))), 5)
                pygame.draw.aalines(SCREEN, (173, 235, 173), False, (self.anchors[i].rightSidePos, (self.anchors[i].x + self.anchors[i].radius * math.cos(self.anchors[i].pointerAngle + TAU/2), self.anchors[i].y + self.anchors[i].radius * math.sin(self.anchors[i].pointerAngle + TAU/2))), 5)

    def update_head_angles(self, angle):
        self.anchors[0].pointerAngle += angle
        if self.anchors[0].pointerAngle > TAU:
            self.anchors[0].pointerAngle -= TAU
        if self.anchors[0].pointerAngle < -TAU:
            self.anchors[0].pointerAngle += TAU
    
    def update_nextBody(self):
        for i in range(self.nAnchor - 1):
            if abs(self.get_distance(self.anchors[i], self.anchors[i+1])) > self.dConstraint:
                self.anchors[i+1].pointerAngle = math.atan2(self.anchors[i].y - self.anchors[i+1].y, self.anchors[i].x - self.anchors[i+1].x)
                self.anchors[i+1].x += self.velocity * math.cos(self.anchors[i+1].pointerAngle)
                self.anchors[i+1].y += self.velocity * math.sin(self.anchors[i+1].pointerAngle)    
                self.anchors[i+1].leftSidePos = [int(self.anchors[i+1].x + self.anchors[i+1].radius * math.cos(self.anchors[i+1].pointerAngle - TAU/4)), int(self.anchors[i+1].y + self.anchors[i+1].radius * math.sin(self.anchors[i+1].pointerAngle - TAU/4))]
                self.anchors[i+1].rightSidePos = [int(self.anchors[i+1].x + self.anchors[i+1].radius * math.cos(self.anchors[i+1].pointerAngle + TAU/4)), int(self.anchors[i+1].y + self.anchors[i+1].radius * math.sin(self.anchors[i+1].pointerAngle + TAU/4))]
        self.display_skin()

    def update_head(self, angle):
        self.update_head_angles(angle)
        self.anchors[0].x = self.anchors[1].x + (self.velocity + self.dConstraint) * math.cos(self.anchors[0].pointerAngle)
        self.anchors[0].y = self.anchors[1].y + (self.velocity + self.dConstraint) * math.sin(self.anchors[0].pointerAngle)
        self.anchors[0].leftSidePos = [self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle - TAU/4), self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle - TAU/4)]
        self.anchors[0].rightSidePos = [self.anchors[0].x + self.anchors[0].radius * math.cos(self.anchors[0].pointerAngle + TAU/4), self.anchors[0].y + self.anchors[0].radius * math.sin(self.anchors[0].pointerAngle + TAU/4)]

        self.anchors[0].draw_head()
        self.update_nextBody()

def main():
    RUN = True

    list_radius = [24, 20, 18, 17, 17, 17, 18, 18, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 18, 17, 16, 15, 14, 13, 12, 11, 9, 8, 7, 6, 5, 4, 3]

    body = Body(500, 500, list_radius, 3, len(list_radius), 15)
    body.create_body()

    while RUN:
        CLOCK.tick(120)
        SCREEN.fill((15, 15, 15))
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                RUN = False
        
        key = pygame.key.get_pressed()
        if key[pygame.K_q]:
            body.update_head(-0.03)
        elif key[pygame.K_d]:
            body.update_head(0.03)
        else:
            body.update_head(0)

        pygame.display.update()

if __name__ == "__main__":
    main()