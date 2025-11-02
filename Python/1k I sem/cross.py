import turtle

window = turtle.Screen()
window.title("123")
window.bgcolor('white')
window.setup(700, 700)

field = turtle.Turtle()
field.hideturtle()
field.pensize(20)
field.color("gray")
field.penup()
field.speed('fast')

cross = turtle.Turtle()
cross.hideturtle()
cross.pensize(20)
cross.color("blue")
cross.penup()
cross.speed("fast")
def krest(x, y):
    cross.goto(x, y)
    cross.left(90)
    cross.fd(80)
    cross.left(90)
    cross.fd(80)
    cross.left(135)
    cross.pendown()
    cross.fd(226)
    cross.penup()
    cross.left(135)
    cross.fd(160)
    cross.left(135)
    cross.pendown()
    cross.fd(226)
    cross.penup()
    cross.left(135)

zero = turtle.Turtle()
zero.hideturtle()
zero.pensize(20)
zero.color("red")
zero.speed("fast")
def nolik(x, y):
    if x >= -300 and x <= -100:
        x = -200
    elif x >= -100 and x <= 100:
        x = 0
    else:
        x = 200
    if y >= -300 and y <= -100:
        y = -200
    elif y >= -100 and y <= 100:
        y = 0
    else:
        y = 200
    zero.penup()
    zero.goto(x, y)
    zero.left(90)
    zero.fd(80)
    zero.left(90)
    zero.pendown()
    zero.circle(80, 360)

field.goto(-300, 300)
field.pendown()
for side in range(4):
    field.fd(600)
    field.right(90)
field.fd(200)
field.right(90)
field.fd(600)
field.left(90)
field.fd(200)
field.left(90)
field.fd(600)
field.right(90)
field.fd(200)
field.right(90)
field.fd(200)
field.right(90)
field.fd(600)
field.left(90)
field.fd(200)
field.left(90)
field.fd(600)

window.onclick(nolik)
window.mainloop()