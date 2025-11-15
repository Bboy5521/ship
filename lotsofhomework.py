import random,pgzrun

WIDTH, HEIGHT = 800, 600
ship = Actor("ship")
ship.pos = WIDTH / 2, HEIGHT / 2  
SPEED = 5

def draw():
    screen.clear()
    ship.draw()

def update():
    if keyboard.up:
        ship.y -= SPEED
    if keyboard.down:
        ship.y += SPEED
pgzrun.go()
