from tkinter import *
window = Tk()
window.title("Personal Bio Form")
window.geometry("500x500")

title_label=Label(window, text="Personal Bio Form", bg="pink", fg="white").grid(row=0, column=3, columnspan=2)
#.grid(row=0, column=0, columnspan=2)title_label.pack(pady=20)

name_label=Label(window, text="Name", bg="pink", fg="white").grid(row=2, column=2, columnspan=2)
name_entry=Entry(window, bg="pink").grid(row=2, column=10, columnspan=2)


age_label=Label(window, text="Age", bg="pink", fg="white").grid(row=4, column=2, columnspan=2)
age_entry=Entry(window, bg="pink").grid(row=4, column=10, columnspan=2)

hobby_label=Label(window, text="Hobby", bg="pink", fg="white").grid(row=6, column=2, columnspan=2)
hobby_entry=Entry(window, bg="pink").grid(row=6, column=10, columnspan=2)



frame = Frame(window, relief=RAISED, borderwidth=3)
frame.grid(row=8, column=10, columnspan=2)
about_label=Label(window, text="About me", bg="pink", fg="white").grid(row=8, column=2, columnspan=2)
about_text=Text(frame, width=35, height=4,  bg="pink").pack()

Button(window, text="show my card", bg="pink", fg="white").grid(row=10, column=2, columnspan=2)


window.mainloop()
