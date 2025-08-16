import tkinter as tk
from tkinter import *

def play_again():
    play = Button(text="Click to play", font=("Times", 14), command=welcome_screen, bg="white",fg="black")
    play.pack(side=TOP)

def clear_and_add_new():
    for widget in win.winfo_children():
        widget.destroy()

def welcome_screen():
    clear_and_add_new()
    title = Label(text="""Welcome to Treasure Island. Your mission is to find the treasure. 
    You're at the crossroad. Where do you want to go?""", font=("Times", 16), pady=50, bg="black", fg="white")
    title.pack(side=TOP)
    add_options()

def fell_into_hole():
    clear_and_add_new()
    game_over_1 = Label(text="""You fell into a hole. GAME OVER!""", font=("Times", 16), pady= 150, bg="black", fg="white")
    game_over_1.pack(side=TOP)
    play_again()

def angry_trout():
    clear_and_add_new()
    game_over_2 = Label(text="""You get attacked by an angry trout. GAME OVER!""", font=("Times", 16), pady=150, bg="black", fg="white")
    game_over_2.pack(side=TOP)
    play_again()

def red_door():
    clear_and_add_new()
    game_over_3 = Label(text="""It is a room full of fire. GAME OVER!""", font=("Times", 16), pady=150, bg="black", fg="white")
    game_over_3.pack(side=TOP)
    play_again()

def yellow_door():
    clear_and_add_new()
    end_win = Label(text="""You found the treasure, You Win!""", font=("Times", 16), pady=150, bg="black", fg="white")
    end_win.pack(side=TOP)
    play_again()

def blue_door():
    clear_and_add_new()
    game_over_4 = Label(text="""You enter a room of beasts. GAME OVER!""", font=("Times", 16), pady=150, bg="black", fg="white")
    game_over_4.pack(side=TOP)
    play_again()

def add_options():
    choose_left = Button(text="Left", font=("Times", 14), height=4, padx=170, command=question2)
    choose_left.pack(side=LEFT)

    choose_right = Button(text="RIGHT", font=("Times", 14),height=4, padx=170, command=fell_into_hole)
    choose_right.pack(side=RIGHT)

def question2():
    clear_and_add_new()
    question_lake = Label(text="""You have come to a lake. There is an island in the middle of the lake. 
    What do you do?""", font=("Times", 16), pady=50, bg="black", fg="white")
    question_lake.pack()

    wait = Button(text="Wait for a boat.", font=("Times", 14), height=4, padx=170, command=question3)
    wait.pack(side=LEFT )

    swim = Button(text="Swim Across", font=("Times", 14),height=4, padx=170, command=angry_trout)
    swim.pack(side=RIGHT)

def question3():
    clear_and_add_new()
    question_lake = Label(text="""You arrive at the island unharmed. There is a house with three doors.  
    Which door do you choose?""", font=("Times", 16), pady=50, padx=10)
    question_lake.pack()

    red = Button(text="Red Door", font=("Times", 14), height=4, padx=85, command=red_door)
    red.pack(side=LEFT, expand=True)

    yellow = Button(text="Yellow Door", font=("Times", 14), height=4, padx=85, command=yellow_door)
    yellow.pack(side=LEFT,expand=True)

    blue = Button(text="Blue Door", font=("Times", 14), height=4, padx=85,command=blue_door)
    blue.pack(side=LEFT, expand=True)

win = tk.Tk()
win.title("Treasure Island")
win.geometry("800x600")
win.config(bg="black")

welcome_title = Label(text="""Treasure Island Adventure""", font=("Times", 45), pady=50, bg="black", fg="white")
welcome_title.pack(side=TOP)
play_again()

win.mainloop()