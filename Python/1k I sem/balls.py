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
ball.goto(100, 100)
dx, dy = 2.6, 4.6
ballx, bally = 50, 50
ball.speed('fastest')
ball.showturtle()

while True:
    ball.goto(ballx + dx, bally + dy)
    ballx = ball.xcor()
    bally = ball.ycor()
    if ballx < -220 or ballx > 220:
        dx *= -1
    if bally < -220 or bally > 220:
        dy *= -1