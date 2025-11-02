import turtle
window = turtle.Screen()
window.title("Отскок шарика")
window.bgcolor('green')
window.setup(600, 600)

ball = turtle.Turtle('circle')
ball.turtlesize(2)
ball.hideturtle()
ball.color('gold')
ball.penup()

ball1 = turtle.Turtle('circle')
ball1.turtlesize(2)
ball1.hideturtle()
ball1.color('blue')
ball1.penup()

ball2 = turtle.Turtle('circle')
ball2.turtlesize(2)
ball2.hideturtle()
ball2.color('pink')
ball2.penup()

box = turtle.Turtle()
box.hideturtle()
box.pensize(20)
box.color("white")
box.penup()

box.goto(-250, 250)
box.pendown()
for side in range(4):
    box.fd(500)
    box.right(90)

import random

dx, dy = random.triangular(-5, 5), random.triangular(-5, 5)
ballx, bally = random.randint(-219, 219), random.randint(-219, 219)
ball.speed('fastest')
ball.showturtle()

dx1, dy1 = random.triangular(-5, 5), random.triangular(-5, 5)
ballx1, bally1 = random.randint(-219, 219), random.randint(-219, 219)
ball1.speed('fastest')
ball1.showturtle()

dx2, dy2 = random.triangular(-5, 5), random.triangular(-5, 5)
ballx2, bally2 = random.randint(-219, 219), random.randint(-219, 219)
ball2.speed('fastest')
ball2.showturtle()

while True:
    ball.goto(ballx + dx, bally + dy)
    ballx = ball.xcor()
    bally = ball.ycor()
    if ballx < -220 or ballx > 220:
        dx *= -1
    if bally < -220 or bally > 220:
        dy *= -1
    
    ball1.goto(ballx1 + dx1, bally1 + dy1)
    ballx1 = ball1.xcor()
    bally1 = ball1.ycor()
    if ballx1 < -220 or ballx1 > 220:
        dx1 *= -1
    if bally1 < -220 or bally1 > 220:
        dy1 *= -1
    
    ball2.goto(ballx2 + dx2, bally2 + dy2)
    ballx2 = ball2.xcor()
    bally2 = ball2.ycor()
    if ballx2 < -220 or ballx2 > 220:
        dx2 *= -1
    if bally2 < -220 or bally2 > 220:
        dy2 *= -1