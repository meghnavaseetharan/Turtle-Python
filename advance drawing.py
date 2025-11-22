import turtle as t
import random as r
#advance drawing
t.speed(0)
t.bgcolor("black")
def horizontal(x):
    for _ in range(100):
        ry=r.randint(-100,100)
        t.goto(x,ry)
        t.goto(0,0)

def vertical(y):
    for _ in range(100):
        rx=r.randint(-100,100)
        t.goto(rx,y)
        t.goto(0,0)
        
t.pencolor("blue")
horizontal(100)

t.pencolor("lightgreen")
horizontal(-100)

t.pencolor("red")
vertical(100)

t.pencolor("yellow")
vertical(-100)