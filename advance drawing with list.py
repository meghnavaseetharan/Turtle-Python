import turtle as t

advancecolor = ["Red","orange","yellow","green","blue","purple","pink","aqua","navy","lime","white","silver","coral"]
size = len(advancecolor)
t.bgcolor("black")
for m in range(size):
    t.pencolor(advancecolor[m])
    t.pensize(4)
    t.circle(50)
    t.setheading(m*30)