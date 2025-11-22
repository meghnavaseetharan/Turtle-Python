import turtle
t=turtle.Turtle()
turtle.bgcolor("pink")
t.color('peachpuff')
t.penup()
t.goto(-50,-100)
t.pendown()


t.fillcolor('peachpuff')
t.begin_fill()
for _ in range(4):
  t.forward(100)
  t.left(90)
t.end_fill()

t.fillcolor('brown')
t.begin_fill()
t.forward(20)
t.left(90)
t.color('brown')
t.forward(50)
t.right(90)
t.forward(30)
t.right(90)
t.forward(50)
t.left(90)
t.end_fill()


t.penup()
t.goto(-70,0)
t.pendown()
t.fillcolor('brown')
t.begin_fill()
for _ in range(3):
  t.forward(140)
  t.left(120)
t.end_fill()