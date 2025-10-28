from tkinter import *

window = Tk()
window.title("TEST APP")
window.geometry("500x400")

greeting = Label(text="Hello User", fg='Black',bg="white")
button = Button(text="Click Me",bg="white",fg="black")
entry = Entry(fg="black",bg="yellow",width=50)
greeting.pack()
entry.pack()
button.pack()

window.mainloop()

