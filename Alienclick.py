import pgzrun
from random import randint

TITLE="Good Shot"

WIDTH=400
HEIGHT=400

message=""
alien=Actor('alien')

def draw():
    screen.clear()
    alien.draw()

pgzrun.go()