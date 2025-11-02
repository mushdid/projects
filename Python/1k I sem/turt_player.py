import turtle
window = turtle.Screen()
window.title("Управление")
window.bgcolor('green')
window.setup(600, 600)

player = turtle.Turtle('turtle')
player.turtlesize(2)
# ball.hideturtle()
player.color('gold')
player.penup()
player.speed(0)
player.goto(0, -250)
player.left(90)

def move_right():
    x = player.xcor()
    x += 15
    player.setx(x)

def move_left():
    x = player.xcor()
    x -= 15
    player.setx(x)

import random
def create_enemy():
    enemy = turtle.Turtle()
    enemy.shape('circle')
    enemy.color("pink")
    enemy.penup()
    enemy.speed(0)
    x = random.randint(-250, 250)
    y = random.randint(100, 250)
    enemy.goto(x,y)
    return enemy

window.listen()
window.onkeypress(move_right, 'Right')
window.onkeypress(move_left, 'Left')

enemies = []
enemies.append(create_enemy())
islost = False
counter = 0

while(True):
    counter += 1
    for enemy in enemies:
        y = enemy.ycor()
        y -= 5
        enemy.sety(y)
        if enemy.ycor() > -300:
            enemy.goto(random.randint(-250, 250), random.randint(100, 250))
        if enemy.distance(player) < 20:
            window.bgcolor("red")
            player.bgcolor("white")
            enemy.goto(400, 400)
            islost = True
    if counter == 100 and len(enemies) < 5:
        enemies.append(create_enemy())
        counter = 0
    if islost:
        break