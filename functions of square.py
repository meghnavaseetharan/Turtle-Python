import turtle
t=turtle.Turtle()
def square():
    for _ in range(4):
        t.forward(100)
        t.left(90)

t.penup()
t.goto(-150,50)
t.pendown()
square()

t.penup()
t.goto(0,10)
t.pendown()
square()

t.penup()
t.goto(+150,50)
t.pendown()
square()
    
