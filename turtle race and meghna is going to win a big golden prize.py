import turtle as t
import random 
t1 = t.Turtle()
t1.penup()
t2 = t.Turtle()
t2.penup()
t3 = t.Turtle()
t3.penup()

t1.goto(-150,100)
t2.goto(-150,-100)

t1.shape("turtle")
t2.shape("turtle")
t3.shape("turtle")

t1.color("green")
t2.color("gold")
t3.color("light green")

t.bgcolor("lightblue")
for _ in range(100):
    t1.forward(random.randint(1,5))
    t2.forward(random.randint(1,5))
    
if t1.xcor()>t2.xcor():
    winner ="t1 is a winner!"
elif t1.xcor()<t2.xcor():
    winner ="t2 is a winner!"
else:
    winner ="is's a tie!"
    
t.hideturtle()
t.penup()
t.goto(-100,+120)
t.write(winner,font=("Arial",20,"bold"))    
