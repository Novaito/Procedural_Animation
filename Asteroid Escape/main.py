import pygame, random
import spacecraft, asteroid

pygame.init()

WIDTH, HEIGHT = 1300, 900
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()
fps = 120



class Game:
    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font("./Asteroid Escape/font/PS2P.ttf", 16)
        self.fontOver = pygame.font.Font("./Asteroid Escape/font/PS2P.ttf", 36)
        self.Over = False
        self.replay = False
    
    def draw(self):
        txt_score = self.font.render("Score : {}".format(self.score), True, (255, 255, 255))
        rect_score = txt_score.get_rect()
        rect_score.center = (WIDTH - rect_score.width // 2 - 10, rect_score.height // 2 + 5)
        score_bg = pygame.Rect(rect_score.x - 20, rect_score.y - 5, rect_score.width + 30, rect_score.height + 10)
        pygame.draw.rect(SCREEN, (61, 61, 61), score_bg, border_bottom_left_radius=10)
        SCREEN.blit(txt_score, rect_score)

    def over(self, player, rock, color1, color2):
        rock.draw(SCREEN)
        player.draw(SCREEN, False, False)

        final_score = self.fontOver.render('Score : {}'.format(self.score), True, (255, 255, 255))
        rect_final = final_score.get_rect()
        rect_final.center = (WIDTH // 2, HEIGHT // 4)
        SCREEN.blit(final_score, rect_final)

        retry = self.fontOver.render("RETRY", True, (255, 255, 255))
        rect_txt = retry.get_rect()
        rect_txt.center = (WIDTH // 2, HEIGHT // 2)
        self.bg_retry = pygame.Rect(rect_txt.x - 4, rect_txt.y - 6, rect_txt.width + 8, rect_txt.height + 12)
        pygame.draw.rect(SCREEN, color1, self.bg_retry)
        pygame.draw.rect(SCREEN, color2, self.bg_retry, width=2)
        SCREEN.blit(retry, rect_txt)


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
    


def main():
    while True:
        key = {'Q' : False, 'D': False}

        list_asteroid = []
        game = Game()
        player = spacecraft.SpaceCraft((WIDTH//2, HEIGHT - 75), 3.7)
        astd = asteroid.Asteroid(HEIGHT, random.randint(0, WIDTH))
        list_asteroid.append(astd)

        rockSpeed = astd.y_end
        incrRockSpeed = False
        varSpeedCraft = 0.019

        t = 0.0017
        Colordegree1 = 0
        Colordegree2 = 180
        t_degree = 4
        var_t_pressingKey = 0
        spawnConst = 1
        run = True


        while run:
            CLOCK.tick(fps)
            SCREEN.fill((15, 15, 15))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()
                    if event.key == pygame.K_q:
                        key['Q'] = True
                    if event.key == pygame.K_d:
                        key['D'] = True
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_q:
                        if key['D'] is False and key['Q'] is True:
                            var_t_pressingKey = 0
                        key['Q'] = False
                    if event.key == pygame.K_d:
                        if key['D'] is True and key['Q'] is False:
                            var_t_pressingKey = 0
                        key['D'] = False
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed():
                        if pygame.Rect.collidepoint(game.bg_retry, pygame.mouse.get_pos()):
                            run = False
            
            if game.Over is not True:
                if key['Q'] is True:
                    if var_t_pressingKey < 1:
                        var_t_pressingKey += 0.01
                    player.velocity = var_t_pressingKey * player.coefSpeed
                    player.draw(SCREEN, True, False)
                if key['D'] is True:
                    if var_t_pressingKey < 1:
                        var_t_pressingKey += 0.01
                    player.velocity = var_t_pressingKey * player.coefSpeed
                    player.draw(SCREEN, False, True)
                
                canSpawnRock = False
                rd_pos = random.randint(0, WIDTH - astd.img.get_width() // 2)
                rd_rock = asteroid.Asteroid(HEIGHT, rd_pos)

                for index, rock in enumerate(list_asteroid):
                    rock.draw(SCREEN)
                    rock.t += t
                    if rock.t > 1:
                        list_asteroid.pop(index)
                    canSpawn = rock.isClose(rd_rock)

                    if player.isColliding(rock):
                        game.Over = True
                        last_rock = list_asteroid.pop(index)

                player.draw(SCREEN, False, False)
                game.draw()

                if game.Over is True:
                    for rock in list_asteroid:
                        rock.y_end = rock.y

                # Spawn and increasing speed of objects
                if spawnConst % 37 == 0 and canSpawnRock == False:
                    if incrRockSpeed is True:
                        rd_rock.y_end = rockSpeed
                        incrRockSpeed = False
                    list_asteroid.append(rd_rock)
                if spawnConst % 53 == 0:
                    player.coefSpeed += varSpeedCraft
                if spawnConst * 2 * int(player.coefSpeed) % 13 == 0:
                    incrRockSpeed = True
                    rockSpeed += 2
                
                game.score += 1
                spawnConst += 1
            
            else:
                color1 = convert_rgb(hsv_to_rgb(Colordegree1, 0.7, 0.9))
                color2 = convert_rgb(hsv_to_rgb(Colordegree2, 0.9, 1))
                game.over(player, last_rock, color1, color2)
            
            if Colordegree1 >= 360 - t_degree:
                Colordegree1 = 0
            if Colordegree2 >= 360 - t_degree:
                Colordegree2 = 0
            Colordegree1 += t_degree
            Colordegree2 += t_degree
            
            pygame.display.update()


if __name__ == '__main__':
    main()