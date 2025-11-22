import turtle as t

def triangle():
    for _ in range(3):
       t. forward(100)
       t. left(120)

t.penup()
t.goto(-150,50)
t.pendown()
triangle()

t.penup()
t.goto(0,10)
t.pendown()
triangle()

t.penup()
t.goto(+150,50)
t.pendown()
triangle()