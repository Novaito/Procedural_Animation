import pygame
import random


WIDTH, HEIGHT = 512, 512

pygame.init()
pygame.display.set_caption("Multini Games")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
fps = 6