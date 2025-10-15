import pygame, sys


class Game:
    
    def __init__(self):
        self.grid = [
            [None, None, None],
            [None, None, None],
            [None, None, None]
        ]
        self.case = [
            [None, None, None],
            [None, None, None],
            [None, None, None]
        ]
        self.square = 200
        self.counter = 0
        self.finished = False
    
    def drawGrid(self, screen, WIDTH, HEIGHT):
        i = 0
        j = 0
        for x in range(0, WIDTH, self.square + 3):
            for y in range(0, HEIGHT, self.square + 3):
                case = pygame.Rect(x, y, self.square, self.square)
                self.grid[i][j] = case
                pygame.draw.rect(screen, (215, 215, 215), case)
                j += 1
            j = 0
            i += 1
        for line in range(len(self.grid)):
            for case in range(len(self.grid[line])):
                if self.case[line][case] == 'X':
                    pygame.draw.line(screen, (0, 0, 215), (self.grid[line][case].x + 5, self.grid[line][case].y + 5), (self.grid[line][case].x + self.grid[line][case].width, self.grid[line][case].y + self.grid[line][case].height), 3)
                    pygame.draw.line(screen, (0, 0, 215), (self.grid[line][case].x + 5, self.grid[line][case].y + self.grid[line][case].height - 5), (self.grid[line][case].x + self.grid[line][case].width, self.grid[line][case].y), 3)
                if self.case[line][case] == 'O':
                        pygame.draw.circle(screen, (215, 0, 0), (self.grid[line][case].x + self.grid[line][case].width // 2, self.grid[line][case].y + self.grid[line][case].height // 2), self.square // 2 - 10, 3)


    
    def putX(self, Mpos):
        for list in range(len(self.grid)):
            for rect in range(len(self.grid[list])):
                if Mpos[0] > self.grid[list][rect].x and Mpos[0] < self.grid[list][rect].x + self.grid[list][rect].width:
                    if Mpos[1] > self.grid[list][rect].y and Mpos[1] < self.grid[list][rect].y + self.grid[list][rect].width:
                        if self.case[list][rect] is None:
                            self.case[list][rect] = 'X'
                            self.counter += 1

    def putO(self, Mpos):
        for list in range(len(self.grid)):
            for rect in range(len(self.grid[list])):
                if Mpos[0] > self.grid[list][rect].x and Mpos[0] < self.grid[list][rect].x + self.grid[list][rect].width:
                    if Mpos[1] > self.grid[list][rect].y and Mpos[1] < self.grid[list][rect].y + self.grid[list][rect].width:
                        if self.case[list][rect] is None:
                            self.case[list][rect] = 'O'
                            self.counter += 1
    
    def isWon(self):
        m = 1
        j = 1
        for i in range(3):
            if self.case[i][j] is not None and self.case[i][j] == self.case[i][j-1] and self.case[i][j+1] == self.case[i][j]:
                self.finished = True
        for k in range(3):
            if self.case[m][k] is not None and self.case[m][k] == self.case[m-1][k] and self.case[m+1][k] == self.case[i][j]:
                self.finished = True
        m = 1
        j = 1
        if self.case[m][j] is not None:
            if self.case[m-1][j-1] == self.case[m][j] and self.case[m+1][j+1] == self.case[m][j]:
                self.finished = True
            elif self.case[m-1][j+1] == self.case[m][j] and self.case[m+1][j-1] == self.case[m][j]:
                self.finished = True

def mainloop(screen, WIDTH, HEIGHT):
    clock = pygame.time.Clock()
    game = Game()
    run = True

    while run:
        screen.fill((15, 15, 15))
        clock.tick(60)

        game.drawGrid(screen, WIDTH, HEIGHT)
        game.isWon()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    game.putX(pygame.mouse.get_pos())
                if event.button == 3:
                    game.putO(pygame.mouse.get_pos())
                if game.finished is True:
                            game.finished = False
                            game.case = [
                                [None, None, None],
                                [None, None, None],
                                [None, None, None]
                            ]
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()

        pygame.display.update()