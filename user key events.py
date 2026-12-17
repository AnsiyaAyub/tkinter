from tkinter import *

screen = Tk()
screen.geometry("350x400")
screen.title("user key events")

def handlekey(event):
    print(event.char)

screen.bind("<Key>",handlekey)

def handlemouse(event):
    print("the button was clicked")

button = Button(text = "click me")
button.pack()

button.bind("<Button-1>",handlemouse)

screen.mainloop()