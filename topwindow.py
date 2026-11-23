from tkinter import *

root = Tk()
root.title("main window")
root.geometry("400x300")

def topwin():
    top = Toplevel()
    top.title("toplevel")
    top.geometry("180x100")

    l2 = Label(top, text="This is a Toplevel window")
    l2.pack()

    top.mainloop()

l = Label(root, text="This is the main window")
btn = Button(root, text="Click here to open another window", command=topwin)

l.pack()
btn.pack()

root.mainloop()