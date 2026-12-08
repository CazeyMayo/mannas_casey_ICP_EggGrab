import pygame as pg

WIDTH =1024
HEIGHT = 768
TILESIZE = 32
FPS = 60
#Colors

WHITE       = (255,255,255)
BLUE        = (50,50, 255)
GREEN       = (50, 255, 50)
YELLOW      = (255, 255, 0)
BLACK       = (0, 0, 0)
ORANGE      = (253,190,2)
LIGHT_BLUE  = (70,130,180)
DARK_BLUE   = (0,0,128)
LIGHT_GRAY  = (200, 200, 200)
GRAY        = (128, 128, 128)
DARK_GRAY   = (64, 64, 64)
RED         = (255, 0, 0)
CYAN        = (0, 255, 255)
MAGENTA     = (255, 0, 255)
LIME        = (50, 205, 50)
AQUA        = (0, 128, 128)
PURPLE      = (128, 0, 128)
PINK        = (255, 192, 203)
GOLD        = (255, 215, 0)
BROWN       = (99,81,71)
GUNMETAL_GRAY  = (53,62,67)

#Player settings
PLAYER_ACC = 100
PLAYER_FRIC = -0.1
PLAYER_HIT_RECT = pg.Rect(0,0,TILESIZE, TILESIZE)

def object_hit_rect(object, x, y, tiles, over_lapping):
    OBJECT_HIT_RECT = pg.Rect(x*tiles, y*tiles, TILESIZE+over_lapping, TILESIZE+over_lapping)
    return OBJECT_HIT_RECT