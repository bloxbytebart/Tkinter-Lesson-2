from tkinter import *
from PIL import ImageTk, Image

root = Tk()
root.title("Image File")
root.geometry("400x400")

upload = Image.open("Image.png")
image = ImageTk.PhotoImage(upload)


label = Label(root, image=image, height = 350, width=350)
label.place(x=50, y=0)
label2 = Label(root, text = "This is how you open a text file using tkinter lib.")
label2.place(x=40, y=360)
label.pack()
label2.pack()

root.mainloop()


