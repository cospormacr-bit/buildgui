import  tkinter as tk
import random

window=tk.Tk()
window.title("Rock Paper Scissor Game")
window.geometry("400x400")
window.configure(bg="orange")

#creating functions
def play_game(player_choice):
    choices=["Rock","Paper","Scissor"]
    computer_choice=random.choice(choices)

    player_label.config(text="Player: " + player_choice)
    computer_label.config(text="Computer: " + player_choice)

    if player_choice==computer_choice:
        result="Its A Tie!"

    elif player_choice=="paper" and computer_choice=="rock":
        result="Player Wins!"

    elif player_choice=="rock" and computer_choice=="scissors":
        result="Player Wins!"

    elif player_choice=="scissors" and computer_choice=="paper":
        result="Player Wins!"

    else:
        result="Computer Wins!"

    result_label.config(text=result)



title_label = tk.Label(
    window,
    text="Rock Paper Scissors",
    font=("Arial", 18, "bold"),
    bg="orange"
)
title_label.pack(pady=20)

instructions = tk.Label(
    window,
    text="Choose Your Option",
    font=("Arial", 14, "bold"),
    bg="orange"
)
instructions.pack()

rock_button=tk.Button(
    window,
    text="rock",
    width=12,
    command=lambda:play_game("rock")
)
rock_button.pack(pady=5)

paper_button=tk.Button(
    window,
    text="paper",
    width=12,
    command=lambda:play_game("paper")
)
rock_button.pack(pady=5)

scissors_button=tk.Button(
    window,
    text="scissors",
    width=12,
    command=lambda:play_game("scissors")
)
rock_button.pack(pady=5)

player_label = tk.Label(
    window, text="Player: ",
    font=("Arial", 12), bg="lightblue"
)
player_label.pack(pady=5)
computer_label = tk.Label(
    window, text="Computer: ",
    font=("Arial", 12), bg="lightblue"
)
computer_label.pack(pady=5)
# Display winner
result_label = tk.Label(
    window, text="Result will appear here",
    font=("Arial", 14, "bold"), bg="lightblue"
)
result_label.pack(pady=15)



result_label=tk.Label()

window.mainloop()