import turtle as t
import random as r

def up():
    t.setheading(90)
    t.forward(100)

def left():
    t.setheading(180)
    t.forward(100)

def down():
    t.setheading(270)
    t.forward(100)

def right():
    t.setheading(0)
    t.forward(100)

t.listen()
t.onkey(right,"Right")

t.onkey(left,"Left")
t.onkey(up,"Up")

t.onkey(down,"Down")
t.mainloop()