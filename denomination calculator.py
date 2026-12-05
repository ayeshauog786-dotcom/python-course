from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title("denomination calculator")
window.geometry("650x400")

image = Image.open("cash.png")
#image= Image.resize((300,300))
photo = ImageTk.PhotoImage(image)

Label(window, image=photo, bg="lightblue").place(x=180, y=20)
label = Label(window, text="Hey User, welcome to denomination calculator", bg="lightblue").place(x=180, y=330)
def message():
    if messagebox.showinfo("do you want to calculate the denomination count") == "ok":
       #topwin()
       pass
Button(window,text="let's get started", command=message, fg="white", bg="brown").place(x=260, y=360)


window.mainloop()