import pygame
import random


clock = pygame.time.Clock()
fps = 60

class Game:

    def __init__(self, WIDTH, HEIGHT):
        self.topground = pygame.image.load('Multini Games/img/Tile_2.png')
        self.bottomground = pygame.image.load('Multini Games/img/Tile_8.png')
        self.groundCollide = []
        for x in range(0, WIDTH + self.topground.get_width(), self.topground.get_width()-1):
            topRect = self.topground.get_rect()
            topRect.center = (x, HEIGHT - self.topground.get_height())
            bottomRect = self.bottomground.get_rect()
            bottomRect.center = (x, HEIGHT - self.bottomground.get_height() // 64)
            
            self.groundCollide.append([topRect, bottomRect])

        self.score = 0
        self.start = False
        self.font = pygame.font.Font('Multini Games/font/PS2P.ttf', 16)
        self.fontOver = pygame.font.SysFont('Multini Games/font/PS2P.ttf', 34)
        self.canSpawn = False
        self.Over = False

    def drawGround(self, screen):
            for rect in self.groundCollide:
                screen.blit(self.topground, rect[0])
                screen.blit(self.bottomground, rect[1])
    
    def draw(self, screen, WIDTH, HEIGHT):
        scoreT = self.font.render('Score : {}'.format(int(self.score)), True, (225, 225, 225))
        scoreR = scoreT.get_rect()
        scoreR.center = (WIDTH-125, 25)
        screen.blit(scoreT, scoreR)

        if self.start is False:
            textWaiting = self.font.render('Press INSERT to start', True, (225, 225, 225))
            rectW = textWaiting.get_rect()
            rectW.center = (WIDTH // 2, HEIGHT // 2)
            screen.blit(textWaiting, rectW)
    
    def over(self, screen, WIDTH, HEIGHT):
        scoreT = self.font.render('Score : {}'.format(int(self.score)), True, (225, 225, 225))
        scoreR = scoreT.get_rect()
        scoreR.center = (WIDTH-125, 25)
        screen.blit(scoreT, scoreR)

        textOver = self.fontOver.render('GAME OVER', True, (110, 79, 22))
        rectO = textOver.get_rect()
        rectO.center = (WIDTH // 2, HEIGHT // 2)
        screen.blit(textOver, rectO)



class Player:

    def __init__(self, game):
        self.body_img = [pygame.image.load('Multini Games/img/assetPlayer/walk1.png'), pygame.image.load('Multini Games/img/assetPlayer/walk2.png'), pygame.image.load('Multini Games/img/assetPlayer/walk3.png')]
        self.jump_img = pygame.image.load('Multini Games/img/assetPlayer/jump.png')
        self.img_rendering = self.body_img[0]
        self.t_jump = 0
        self.walking = False
        self.jumping = False

        self.Ground_pos = [120, game.groundCollide[0][0].y + 14]
        self.High_Jpoint = [120, game.groundCollide[0][0].y - 160]
        self.pos = self.Ground_pos
        self.hitbox = pygame.Rect(self.pos[0] - self.img_rendering.get_width() // 2, self.pos[1] - self.img_rendering.get_height() // 2, self.img_rendering.get_width(), self.img_rendering.get_height())
    
    def drawPlayer(self, screen, game, t):
            if self.walking is True and self.jumping is False:
                # Cinematic walking
                if t % 7 == 0:
                    for i in range(len(self.body_img)):
                            if self.img_rendering == self.body_img[i] and i < len(self.body_img)-1:
                                self.img_rendering = self.body_img[i+1]
                                break
                            if self.img_rendering == self.body_img[i] and i == len(self.body_img)-1:
                                self.img_rendering = self.body_img[0]
            if self.jumping is True and self.walking is False:
                # Jump img
                self.img_rendering = self.jump_img
            if self.jumping is False and self.walking is False:
                # Standing
                #print('stand')
                if self.pos[1] >= game.groundCollide[0][0].y - 15:
                    self.img_rendering = self.body_img[0]

            bodyRect = self.img_rendering.get_rect()
            bodyRect.center = self.pos
            screen.blit(self.img_rendering, bodyRect)
            self.hitbox = pygame.Rect(self.pos[0] - self.img_rendering.get_width() // 2, self.pos[1] - self.img_rendering.get_height() // 2, self.img_rendering.get_width(), self.img_rendering.get_height())
            pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 3)
    
    def jump(self):
        stepT = 0.015
        if self.t_jump >= 1 and self.jumping is True:
            self.jumping = False
            self.t_jump = 0
        if self.t_jump >= 1 and self.jumping is False:
            self.t_jump = 0
            self.walking = True

        if self.jumping is True and self.t_jump < 1:
            p0_y = (1 - self.t_jump) * self.Ground_pos[1]
            p1_y = self.t_jump * self.High_Jpoint[1]
            self.pos = [120, p0_y + p1_y]
            self.hitbox.x, self.hitbox.y = self.pos[0] - self.img_rendering.get_width() // 2, self.pos[1] - self.img_rendering.get_height() // 2
        if self.t_jump < 1 and self.jumping is False:
            stepT = 0.015
            p0_y = (1 - self.t_jump) * self.High_Jpoint[1]
            p1_y = self.t_jump * self.Ground_pos[1]
            self.pos = [120, p1_y + p0_y]
            self.hitbox.x, self.hitbox.y = self.pos[0] - self.img_rendering.get_width() // 2, self.pos[1] - self.img_rendering.get_height() // 2
        self.t_jump += stepT


class Obstacle:

    def __init__(self, WIDTH, game):
        self.type_img = [pygame.image.load('Multini Games/img/Object_3.png'), pygame.image.load('Multini Games/img/Object_121.png'), pygame.image.load('Multini Games/img/Object_5.png')]
        self.rd = random.randint(0,2)
        self.img_rendering = self.type_img[self.rd]
        self.height = self.img_rendering.get_height()
        self.width = self.img_rendering.get_width()
        self.t = 0
        if self.rd == 1:
            self.pos = [WIDTH + self.width, game.groundCollide[0][0].y+30]
            self.hitbox = pygame.Rect(self.pos[0], self.pos[1] + 20, self.width, 10)
        elif self.rd == 2:
            self.pos = [WIDTH + self.width, game.groundCollide[0][0].y+28]
            self.hitbox = pygame.Rect(self.pos[0], self.pos[1], self.width, self.height - 35)
        else:
            self.pos = [WIDTH + self.width, game.groundCollide[0][0].y+28]
            self.hitbox = pygame.Rect(self.pos[0] + 5, self.pos[1], self.width - 6, self.height)
    
    def update(self, screen, WIDTH):
        if self.pos[0] >= -self.img_rendering.get_width() and self.pos[0] <= WIDTH + self.img_rendering.get_width():
            obRect = self.img_rendering.get_rect()
            obRect.center = self.pos
            screen.blit(self.img_rendering, obRect)

        if self.rd == 1:
            self.hitbox = pygame.Rect(self.pos[0] - self.width // 2 + 9, self.pos[1] - self.height // 2 + 6, self.width - 17, self.height - 4)
            pygame.draw.rect(screen, (0, 0, 255), self.hitbox, 3)
        elif self.rd == 2:
            lawn = pygame.image.load('Multini Games/img/Object_6.png')
            if self.rd == 2:
                lawn1R = lawn.get_rect()
                lawn1R.center = (self.pos[0] + 1, self.pos[1] + 21)
                screen.blit(lawn, lawn1R)
            self.hitbox = pygame.Rect(self.pos[0]  - self.width // 2 + 1, self.pos[1]  - self.height // 2, self.width - 1, self.height - 28)
            pygame.draw.rect(screen, (0, 0, 255), self.hitbox, 3)
        else:
            self.hitbox = pygame.Rect(self.pos[0]  - self.width // 2 + 5, self.pos[1] - self.height // 2 + 4, self.width - 12, self.height - 4)
            pygame.draw.rect(screen, (0, 0, 255), self.hitbox, 3)
    
    def move(self, WIDTH, score):
        stepT = 0.003
        if score > 1840 and score < 7840:
            stepT = 0.0045
        if score > 7840 and score < 15320:
            stepT = 0.0065
        if score > 15320 and score < 27000:
            stepT = 0.0095
        if score > 35400 and score < 77220:
            stepT = 0.0115
        
        if self.pos[0] >= -self.width:
            p0 = (1 - self.t) * WIDTH + self.width
            p1 = self.t * (-self.width)
            self.pos[0] = p0 + p1
        self.t += stepT



def start(screen, WIDTH, HEIGHT, run, game):

    t = 0
    space = False
    player = Player(game)
    player.walking = True
    list_obstacle = []

    while run:

        screen.fill((33, 169, 196))
        clock.tick(60)
        t += 1
        if game.Over is not True:
            if game.score < 1800:
                game.score += 1
            elif game.score < 7840:
                game.score += 1.3
            elif game.score < 27000:
                game.score += 1.7
            elif game.score < 77220:
                game.score += 2.2
            else:
                game.score += 2.4


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                if event.key == pygame.K_SPACE:
                    if player.jumping is False and player.walking is not False:    
                        space = True
                        player.jumping = True
                        player.walking = False
                        player.img_rendering = player.jump_img
                if event.key == pygame.K_RETURN:
                    if game.Over is True:
                        run = False
                        mainloop(screen, WIDTH, HEIGHT)
        
        if space == True:
            player.jump()
            if player.walking is True:
                space = False
                player.pos = [120, game.groundCollide[0][0].y + 14] # Refresh pos under the collide
                player.hitbox.x, player.hitbox.y = player.pos[0] - player.img_rendering.get_width() // 2, player.pos[1] - player.img_rendering.get_height() // 2
                player.img_rendering = player.body_img[0]
        
        if game.score < 1840:
            if round(game.score) % 191 == 0:
                game.canSpawn = True
        if game.score > 1840 and game.score < 7840:
            if round(game.score) % 261 == 0:
                game.canSpawn = True
        if game.score > 7840 and game.score < 15320:
            if round(game.score) % 303 == 0:
                game.canSpawn = True
        if game.score > 15320 and game.score < 35400:
            if round(game.score) % 411 == 0:
                game.canSpawn = True
        if game.score > 35400 and game.score < 77220:
            if round(game.score) % 475 == 0:
                game.canSpawn = True

        if game.canSpawn is True:
            game.canSpawn = False
            obstacle = Obstacle(WIDTH, game)
            list_obstacle.append(obstacle)
        
        game.drawGround(screen)
        if game.Over is False:
            game.draw(screen, WIDTH, HEIGHT)
            player.drawPlayer(screen, game, t)
        
            for elt in list_obstacle:
                if elt.pos[0] < -elt.width:
                    list_obstacle.pop(0)
                elt.update(screen, WIDTH)
                elt.move(WIDTH, game.score)
                if pygame.Rect.colliderect(player.hitbox, elt.hitbox) is True:
                    game.Over = True
        else:
            game.over(screen, WIDTH, HEIGHT)


        if t == 98:
            t = 0
        pygame.display.update()


def mainloop(screen, WIDTH, HEIGHT):
    game = Game(WIDTH, HEIGHT)
    run = True

    while run:

        screen.fill((33, 169, 196))
        clock.tick(fps)

        game.drawGround(screen)
        game.draw(screen, WIDTH, HEIGHT)


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                if event.key == pygame.K_RETURN:
                    game.start = True
                    game.score = 0
                    start(screen, WIDTH, HEIGHT, run, game)
        
        if run == False:
            pygame.quit()
        pygame.display.update()   