import turtle as t
def dragging (x,y):
    t.ondrag(None)
    t.setheading(t.towards(x,y))
    t.goto(x,y)
    t.ondrag(dragging)
    
def c():
    t.clear()

def rightclick(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()
def main ():
    t.pensize(10)
    t.listen()
    t.ondrag(dragging)
    t.onkey(c,"c")
    t.onscreenclick(rightclick,3)
    t.mainloop()
main()
main()
