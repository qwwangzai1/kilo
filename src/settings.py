import pygame

pygame.font.init()

COLS = 60
ROWS = 30
FONT_SIZE = 18
font = pygame.font.SysFont("Consolas", FONT_SIZE)

img = font.render("a", True, "white")
CHAR_WIDTH = img.get_width()
CHAR_HEIGHT = img.get_height()

cx = 1
cy = 0

text = "asdfjklsadfjlkjsdf"