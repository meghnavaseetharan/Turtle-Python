import turtle as t
t.bgcolor("black")

def square ():
    for _ in range(4):
        t.forward(100)
        t.left(90)


switch = True
for m in range(20):
    if switch:
        t.pencolor("red")
        
        square()
        switch = False
    else:
        t.pencolor("orange")
       
        t.circle(120)
        switch = True
        
    t.setheading(m*20)
        
t.mainloop()