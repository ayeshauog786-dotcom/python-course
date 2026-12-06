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
       topwin()
       
Button(window,text="let's get started", command=message, fg="white", bg="brown").place(x=260, y=360)
def topwin():
    top = Toplevel()
    top.title("Denomination calculator")
    top.geometry("600x350")
    top.configure(bg="lightgrey")

    label=Label(top, text="Enter total amount", bg="lightgrey").place(x=230, y=30)
    entry=Entry(top)
    entry.place(x=220, y=60)
    Label(top, text="2000", bg="lightgray").place(x=180, y=150)
    Label(top, text="500", bg="lightgray").place(x=180, y=190)
    Label(top, text="100", bg="lightgray").place(x=180, y=230)

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    t1.place(x=270, y=150)
    t2.place(x=270, y=190)
    t3.place(x=270, y=230)



    def calculate():
        try:
            amount = int(entry.get())

            n2000 = amount // 2000
            amount = amount % 2000

            n500 = amount // 500
            amount = amount % 500

            n100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(0, n2000)
            t2.insert(0, n500)
            t3.insert(0, n100)

        except ValueError:
            messagebox.showerror("Error", "Enter a valid number!")



    Button(top, text="calculate", command=calculate, bg="brown", fg="white").place(x=250, y=100)

    


window.mainloop()