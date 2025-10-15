
import pygame, sys
import random


clock = pygame.time.Clock()
fps = 60

BLUE = (0, 0, 255)
RED = (255, 0, 0)
BACKGROUND = (15, 15, 15)


key = {'A': False, 'E': False, 'K': False, 'M': False}


class Game:
    
    def __init__(self):
        self.p1score = 0
        self.p2score = 0
        self.font = pygame.font.SysFont(None, 24)
        self.font_score = pygame.font.SysFont('consolas.ttf', 112)
        self.font_win = pygame.font.SysFont('calibri.ttf', 112)
        self.font_replay = pygame.font.SysFont('consolas.ttf', 30)
        self.game_over= False
    
    def Gameupdate(self, screen, WIDTH, HEIGHT):
        #Mid rendering
        pygame.draw.line(screen, (100, 100, 100), (WIDTH//2, 0), (WIDTH//2, HEIGHT), 3)

        # Score Rendering
        P1_score = self.font_score.render('{}'.format(str(self.p1score)), True, (50, 50, 150))
        p1textRect = P1_score.get_rect()
        p1textRect.center = (WIDTH//2 - 50, HEIGHT//2)
        screen.blit(P1_score, p1textRect)

        P2_score = self.font_score.render('{}'.format(str(self.p2score)), True, (150, 50, 50))
        p2textRect = P2_score.get_rect()
        p2textRect.center = (WIDTH//2 + 50, HEIGHT//2)
        screen.blit(P2_score, p2textRect)
    
    def Overupdate(self, screen, WIDTH, HEIGHT, winner):
            if winner == 'player1':
                p1_text = self.font_win.render('Player 1 WON !', True, (62, 62, 200))
                text_rect = p1_text.get_rect()
                text_rect.center = (WIDTH//2 + text_rect.width//2, HEIGHT//2 - text_rect.height//2 - 80)
                screen.blit(p1_text, text_rect)
            if winner == 'player2':
                p2_text = self.font_win.render('Player 2 WON !', True, (200, 62, 62))
                text_rect = p2_text.get_rect()
                text_rect.center = (WIDTH//2 + text_rect.width//2, HEIGHT//2 - text_rect.height//2 - 80)
                screen.blit(p2_text, text_rect)
            



class Player:

    def __init__(self, posx, posy, color):
        self.color = color
        self.rect = pygame.Rect(posx, posy, 5, 100)
        self.speed = 6
    
    def update(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
    
    def moveup(self):
        if self.rect.y - self.speed >= self.speed:
            self.rect.y -= self.speed
    
    def movedown(self, HEIGHT):
        if self.rect.y + self.rect.height + self.speed <= HEIGHT:
            self.rect.y += self.speed



class Ball:

    def __init__(self, posx, posy):
        self.startx = posx
        self.starty = posy
        self.x = posx
        self.y = posy
        self.color = (184, 184, 184)
        self.radius = 10
        self.vector = [random.choice([-1, 1]), random.choice([-1, 1])]
        self.touch = 1
        self.add_touch = False

    def move(self, screen, HEIGHT):
        if self.y + self.radius + self.vector[1] >= HEIGHT:
            self.vector[1] = -abs(self.vector[1])
        if self.y - self.radius - self.vector[1] <= 0:
            self.vector[1] = abs(self.vector[1])
        

        self.x += self.vector[0]
        self.y += self.vector[1]
        if self.x >= 5 or self.x <= HEIGHT - 5:
            pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def goal(self):
        self.x = self.startx
        self.y = self.starty
        self.vector = [random.choice([-1, 1]), random.choice([-1, 1])]
        self.touch = 1




def isColliding(player, ball):
    if player.color == BLUE:
        if ball.x - ball.radius <= player.rect.x + player.rect.width and ball.y >= player.rect.y and ball.y <= player.rect.y + player.rect.height:
            ball.add_touch = False
            ball.touch += 1
            return True
    if player.color == RED:
        if ball.x + ball.radius >= player.rect.x and ball.y >= player.rect.y and ball.y <= player.rect.y + player.rect.height:
            ball.add_touch = False
            ball.touch += 1
            return True
    return False


def start(screen, WIDTH, HEIGHT):
    
    run = True
    game = Game()
    player1 = Player(10, HEIGHT//2 - 40, BLUE)
    player2 = Player(WIDTH - 20, HEIGHT//2 - 40, RED)
    ball = Ball(WIDTH//2, HEIGHT//2)
    over = False

    while run:
        screen.fill(BACKGROUND)
        clock.tick(fps)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    run = False
                    sys.exit()
                if event.key == pygame.K_a:
                    key['A'] = True
                if event.key == pygame.K_e:
                    key['E'] = True
                if event.key == pygame.K_k:
                    key['K'] = True
                if event.key == pygame.K_m:
                    key['M'] = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a:
                    key['A'] = False
                if event.key == pygame.K_e:
                    key['E'] = False
                if event.key == pygame.K_k:
                    key['K'] = False
                if event.key == pygame.K_m:
                    key['M'] = False
        if over == False:
            # Keys movements
            if key['A'] == True:
                player1.moveup()
            if key['E'] == True:
                player1.movedown(HEIGHT)
            if key['K'] == True:
                player2.moveup()
            if key['M'] == True:
                player2.movedown(HEIGHT)
            
            # Update
            player1.update(screen)
            player2.update(screen)
            game.Gameupdate(screen, WIDTH, HEIGHT)
            ball.move(screen, HEIGHT)

            # Speed Ball Variation
            if ball.touch % 4 == 0 and ball.add_touch == False:
                ball.add_touch = True
                if ball.vector[0] < 0:
                    ball.vector[0] -= 1
                else:
                    ball.vector[0] += 1

                if ball.vector[1] < 0:
                    ball.vector[1] -= 1
                else:
                    ball.vector[1] += 1

            # Collide Test
            if isColliding(player1, ball) == True:
                ball.vector[0] = -ball.vector[0]
            if isColliding(player2, ball) == True:
                ball.vector[0] = -ball.vector[0]

            # Goal
            if ball.x <= player1.rect.x:
                game.p2score += 1
                ball.goal()
            if ball.x >= player2.rect.x + player2.rect.width:
                game.p1score += 1
                ball.goal()
        
        # Game Over
        if game.p1score == 5:
            over = True
            screen.fill(BACKGROUND)
            GameOver(game, screen, WIDTH, HEIGHT, 'player1')
            replay_text = game.font_score.render('REPLAY', True, (184, 184, 184))
            button_replay = replay_text.get_rect()
            button_replay.center = (WIDTH//2, HEIGHT//2 + 50)
            screen.blit(replay_text, button_replay)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_replay.collidepoint(pygame.mouse.get_pos()):
                        run = False
                        launchApp(screen, WIDTH, HEIGHT)

        if game.p2score == 5:
            over = True
            GameOver(game, screen, WIDTH, HEIGHT, 'player2')
            replay_text = game.font_score.render('Replay', True, (125, 125, 125))
            button_replay = replay_text.get_rect()
            button_replay.center = (WIDTH//2, HEIGHT//2 + 50)
            screen.blit(replay_text, button_replay)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_replay.collidepoint(pygame.mouse.get_pos()):
                        run = False
                        launchApp(screen, WIDTH, HEIGHT)
        pygame.display.update()

def GameOver(game, screen, WIDTH, HEIGHT, winner):
    screen.fill(BACKGROUND)
    if winner == 'player1':
            p1_text = game.font_win.render('Player 1 WON !', True, (62, 62, 200))
            text_rect = p1_text.get_rect()
            text_rect.center = (WIDTH//2, HEIGHT//2 - text_rect.height//2 - 80)
            screen.blit(p1_text, text_rect)
    if winner == 'player2':
        p2_text = game.font_win.render('Player 2 WON !', True, (200, 62, 62))
        text_rect = p2_text.get_rect()
        text_rect.center = (WIDTH//2, HEIGHT//2 - text_rect.height//2 - 80)
        screen.blit(p2_text, text_rect)


def launchApp(screen, WIDTH, HEIGHT):
    run = True
    game = Game()
    player1 = Player(10, HEIGHT//2 - 40, BLUE)
    player2 = Player(WIDTH - 20, HEIGHT//2 - 40, RED)
    frameRect = 1
    while run:
        screen.fill(BACKGROUND)
        clock.tick(fps)

        font = pygame.font.SysFont('Consolas.ttf', 42)
        start_text = font.render('Press SPACE to start !', True, (204, 204, 204))
        start_rect = start_text.get_rect()
        start_rect.center = (WIDTH//2, HEIGHT//2 - 120)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                if event.key == pygame.K_SPACE:
                    run = False
                    start(screen, WIDTH, HEIGHT)

        # Update
        player1.update(screen)
        player2.update(screen)
        game.Gameupdate(screen, WIDTH, HEIGHT)
        screen.blit(start_text, start_rect)

        frameRect += 1

        pygame.display.update()