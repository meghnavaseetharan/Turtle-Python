import turtle as t
side = int(t.textinput("Size : ","How many side you want?"))
angle = 360/side


for _ in range(side):
    t.forward(130)
    t.left(angle)
    
t.mainloop()