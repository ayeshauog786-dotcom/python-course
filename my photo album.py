from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title("My photo album")
window.geometry("500x400")

label=Label(window, text="My photo album", bg="blue", fg="white").pack()
img=Image.open("pizza.png")
img=img.resize((250,150))
photo=ImageTk.PhotoImage(img)
pic=Label(window, image=photo).pack(pady=5)
def show():
    messagebox.showwarning("You were not supposed to click this button")
btn=Button(window, text="Don't click me", command=show).pack(pady=5)

def show_info():
    messagebox.showinfo("A heart shaped pizza")
btn=Button(window, text="show details", command=show_info).pack(pady=5) 


window.mainloop()

