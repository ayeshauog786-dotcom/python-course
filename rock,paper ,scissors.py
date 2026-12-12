from tkinter import *
from tkinter import messagebox
import random
window = Tk()
window.title("Rock, Paper, Scissors")
window.geometry("650x400")


Label(window, text="Welcome to Rock, Paper, Scissors", bg="lightblue").place(x=180, y=100)
def message():
    if messagebox.showinfo("Game", "Do you want to play the game?") == "ok":
       topwin()
       
Button(window,text="let's get started", command=message, fg="white", bg="brown").place(x=260, y=180)
def topwin():
    top = Toplevel()
    top.title("Rock, Paper, Scissors")
    top.geometry("600x350")
    top.configure(bg="lightgrey") 

    Label(top, text="Choose your option", bg="lightgrey").place(x=250, y=40)
    result = Label(top, text="Your result will appear here", bg="lightgrey").place(x=180, y=250)
    choices = ["Rock", "Paper", "Scissors"]
    winning_combinations = [("Rock", "Scissors"), ("Paper", "Rock"), ("Scissors", "Paper")]

    def rock():
        player = "Rock"
        computer = random.choice(choices)
        if computer == player:
            result = "It's a draw!"
        else:
            result = "Computer wins!"
            for item in winning_combinations:
                if player == item[0] and computer == item[1]:
                    result = "You win!"
                    break
        messagebox.showinfo("Game Result", "You chose Rock\nComputer chose " + computer + "\n" + result)

    def paper():
        player = "Paper"
        computer = random.choice(choices)
        if computer == player:
            result = "It's a draw!"
        else:
            result = "Computer wins!"
            for item in winning_combinations:
                if player == item[0] and computer == item[1]:
                    result = "You win!"
                    break
        messagebox.showinfo("Game Result", "You choose Paper\nComputer chose " + computer + "\n" + result)

    def scissors():
        player = "Scissors"
        computer = random.choice(choices)
        if computer == player:
            result = "It's a draw!"
        else:
            result = "Computer wins!"
            for item in winning_combinations:
                if player == item[0] and computer == item[1]:
                    result = "You win!"
                    break
        messagebox.showinfo("Game Result", "You chose Scissors\nComputer chose " + computer + "\n" + result)

    Button(top, text="Rock", command=rock,
           bg="brown", fg="white").place(x=150, y=150)
    Button(top, text="Paper", command=paper,
           bg="blue", fg="white").place(x=280, y=150)
    Button(top, text="Scissors", command=scissors,
           bg="green", fg="white").place(x=410, y=150)

window.mainloop()
        
        
