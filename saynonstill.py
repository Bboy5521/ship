import random, pyautogui, pgzrun

WIDTH, HEIGHT = pyautogui.size()
print(pyautogui.size())

ship = Actor("ship.png")
ship.pos = WIDTH / 2, HEIGHT-200

SPEED = 5 
enemies=[]
def draw():
    screen.clear()
    ship.draw()

def update():
    enemy= Actor("freiza")
    enemy.pos = random.randint(0,WIDTH),0
    enemy.append(enemy)
    if ship.x<0:
        ship.x=WIDTH
    if ship.x>WIDTH:
        ship.x=0
    
    if keyboard.left:
        ship.x -= SPEED
    if keyboard.right:
        ship.x += SPEED


pgzrun.go()

