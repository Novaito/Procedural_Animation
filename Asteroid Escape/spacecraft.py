import pygame

class SpaceCraft:

    def __init__(self, pos, coefspeed):
        self.x, self.y = pos
        self.coefSpeed = coefspeed
        self.velocity = self.coefSpeed
        self.img = pygame.image.load('./Asteroid Escape/img/spacecraft.png')
        self.hitboxes = []
 
    def draw(self, SCREEN, left, right):
        if left is True:
            self.moveLeft()
        if right is True:
            self.moveRight()
        bodyRect = self.img.get_rect()
        bodyRect.center = self.x, self.y
        SCREEN.blit(self.img, bodyRect)
        self.hitboxes = [pygame.Rect(self.x - self.img.get_width() // 4 + 17, self.y - self.img.get_height() // 2 + 2, self.img.get_width() // 5, self.img.get_height() - 2), pygame.Rect(self.x - self.img.get_width() // 2 + 2, self.y + 6, self.img.get_width() - 4, self.img.get_height() // 2 - 12)]
        pygame.draw.rect(SCREEN, (0, 0, 255), self.hitboxes[0], width=1)
        pygame.draw.rect(SCREEN, (0, 0, 255), self.hitboxes[1], width=1)
    
    def moveRight(self):
        if self.x + self.img.get_width() // 2 <= 1300 - self.velocity:
            self.x += self.velocity
    def moveLeft(self):
        if self.x - self.img.get_width() // 2 >= self.velocity:
            self.x -= self.velocity
    
    def isColliding(self, rock):
        for box in self.hitboxes:
            if rock.isColliding(box):
                return True