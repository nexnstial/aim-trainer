import pygame as pg
import sys
import random

pg.init()
screen = pg.display.set_mode((800, 800))
clock = pg.time.Clock()
pos = (random.randint(200, 600), random.randint(200, 600))
attempts = 0
rect = pg.Rect(*pos, 30, 30)
colors = ['red', 'black']
points = 0
print("Vous devez essayer de cliquer le carré 10 FOIS!")

def draw_rect(pos):
    pg.draw.rect(screen, colors[0], (*pos, 30, 30))

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        if event.type == pg.MOUSEBUTTONDOWN:
            if attempts < 3 and rect.collidepoint(event.pos):
                if points < 10:
                    pos = (random.randint(100, 700), random.randint(100, 700))
                    points += 1
                    rect.topleft = pos
                    print(f"Points: {points}")
            else:
                attempts += 1
                print(f"Essai numéro: {attempts}")
    if attempts == 3:
        print("Vous avez faits trop d'essais!")
        pg.quit()
        sys.exit()
    if points == 10:
        print("Vous avez gagner!")
        pg.quit()
        sys.exit()
    screen.fill(colors[1])
    draw_rect(pos)
    pg.display.flip()
    clock.tick(60)