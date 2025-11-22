import random as r
import turtle as t
def leftclick(x,y):
    t.goto(x,y)
    
def rightclick(x,y):
    color = ["Red","orange","yellow","green","blue","purple","pink","aqua","navy","lime","white","silver","coral","gold"]
    t.pensize(7)
    t.pencolor(r.choice(color))
t.listen()

t.onscreenclick(leftclick,1)
t.onscreenclick(rightclick,3)

t.mainloop()