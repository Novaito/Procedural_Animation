import pygame


class Asteroid:

    def __init__(self, HEIGHT, x):
        self.img = pygame.image.load('./Asteroid Escape/img/asteroid1.png')
        self.y_init = -self.img.get_height()
        self.x = x
        self.y = self.y_init
        self.y_end = HEIGHT + self.img.get_height()
        self.t = 0
        self.brut_hitbox = pygame.Rect(self.x - self.img.get_width() // 2, self.y - self.img.get_height() // 2, self.img.get_width(), self.img.get_height())
    
    def draw(self, SCREEN):
        self.y = (1 - self.t) * self.y_init + self.t * self.y_end
        bodyRect = self.img.get_rect()
        bodyRect.center = self.x, self.y
        SCREEN.blit(self.img, bodyRect)
        self.hitbox = [
            pygame.Rect(self.x - self.img.get_width() // 2, self.y - self.img.get_height() // 2, self.img.get_width(), self.img.get_height() // 2 - 5), 
            pygame.Rect(self.x - self.img.get_width() // 2 + 15, self.y - 10, self.img.get_width() - 30, self.img.get_height() // 2 + 1), 
            pygame.Rect(self.x - self.img.get_width() // 2 + 4, self.y - 10, 16, 29)
            ]
        pygame.draw.rect(SCREEN, (120, 0, 0), self.hitbox[0], width=2)
        pygame.draw.rect(SCREEN, (120, 0, 0), self.hitbox[1], width=2)
        pygame.draw.rect(SCREEN, (120, 0, 0), self.hitbox[2], width=2)
        
    def isClose(self, rd_rect):
        boolean = False
        for rect in self.hitbox:
            if pygame.Rect.colliderect(rect, rd_rect.brut_hitbox):
                boolean = True
        return boolean
    
    def isColliding(self, SpCf_rect):
        for rock_rect in self.hitbox:
            if pygame.Rect.colliderect(rock_rect, SpCf_rect):
                return True