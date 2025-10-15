import pygame, sys
import rpc 
import dino
import tictactoe
import pong



WIDTH, HEIGHT = 512, 512

pygame.init()
pygame.display.set_caption("Multini Games")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
fps = 60


class Menu:

    def __init__(self):
        # 00 : Pong , 01 : TicTacToe , 10 : RockPaperCissor , 11 : Dino
        self.grid = [
            ["Pong", "TicTacToe"],
            ["RockPaperCissors", "Dino"]
        ]
        self.sizeSquare = 253
        self.font = pygame.font.SysFont("Consolas.ttf", 30)
        self.selectRect = pygame.Rect(30, 30, 200, 200)
        self.selecting = "00"
    
    def draw(self):
        i = 0
        j = 0
        for x in range(0, WIDTH, self.sizeSquare + 6):
            for y in range(0, HEIGHT, self.sizeSquare + 6):
                gameCase = pygame.Rect(x, y, self.sizeSquare, self.sizeSquare)
                pygame.draw.rect(screen, (250, 250, 250), gameCase)
                name = self.font.render(self.grid[i][j], True, (21, 21, 21))
                nameRect = name.get_rect()
                nameRect.center = (gameCase.x + gameCase.width // 2, gameCase.y + gameCase.height // 2)
                screen.blit(name, nameRect)
                j+= 1
            j = 0
            i += 1
        pygame.draw.rect(screen, (255, 0, 0), self.selectRect, width=5, border_radius=15)
    

    def moveSelect(self, side):
        if self.selecting == "00":
            if side == "down":
                self.selecting = "10"
                self.selectRect.y += 253
            if side == "right":
                self.selecting = "01"
                self.selectRect.x += 253
        if self.selecting == "01":
            if side == "down":
                self.selecting = "11"
                self.selectRect.y += 253
            if side == "left":
                self.selecting = "00"
                self.selectRect.x -= 253
        if self.selecting == "10":
            if side == "up":
                self.selecting = "00"
                self.selectRect.y -= 253
            if side == "right":
                self.selecting = "11"
                self.selectRect.x += 253
        if self.selecting == "11":
            if side == "up":
                self.selecting = "01"
                self.selectRect.y -= 253
            if side == "left":
                self.selecting = "10"
                self.selectRect.x -= 253
    

    def Gameload(self):
        if self.selecting == "00":
            launchPong()
        if self.selecting == "01":
            pass
        if self.selecting == "10":
            launchttt()
        if self.selecting == "11":
            launchDino()


def launchPong():
    WIDTH, HEIGHT = 800, 600
    pygame.display.set_caption('Pong 1v1')
    pygame.display.set_icon(pygame.image.load('Multini Games/img/iconPong.png'))
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pong.launchApp(screen, WIDTH, HEIGHT)

def launchttt():
    WIDTH, HEIGHT = 609, 609
    pygame.display.set_caption("TIC TAC TOE")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    tictactoe.mainloop(screen, WIDTH, HEIGHT)

def launchDino():
    WIDTH, HEIGHT = 770, 512
    pygame.display.set_caption('Infinity run')
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    dino.mainloop(screen, WIDTH, HEIGHT)


def App():
    menu = Menu()
    run = True

    key = {'left' : False, 'right': False, 'up': False, 'down': False}

    while run:
        screen.fill((15, 15, 15))
        clock.tick(fps)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                if event.key == pygame.K_LEFT:
                    key['left'] = True
                if event.key == pygame.K_RIGHT:
                    key['right'] = True
                if event.key == pygame.K_UP:
                    key['up'] = True
                if event.key == pygame.K_DOWN:
                    key['down'] = True
                if event.key == pygame.K_RETURN:
                    menu.Gameload()
        
        if key['left'] == True:
            menu.moveSelect("left")
            key['left'] = False
        if key['right'] == True:
            menu.moveSelect("right")
            key['right'] = False
        if key['up'] == True:
            menu.moveSelect("up")
            key['up'] = False
        if key['down'] == True:
            menu.moveSelect("down")
            key['down'] = False
        
        menu.draw()
        pygame.display.update()

    sys.exit()


if __name__ == '__main__':
    App()