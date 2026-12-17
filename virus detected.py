from tkinter import *
from tkinter import messagebox

screen = Tk()
screen.geometry("450x400")
screen.title("virus detection")

def checkvirus():
    messagebox.showwarning("Alert","Virus Detected.")

button = Button(text = "Check virus",command = checkvirus)
button.pack()

screen.mainloop()