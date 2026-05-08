import random
import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Dice Rolling Simulator")
root.geometry("400x350")
root.config(bg="lightblue")

# Dice symbols
dice_faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}

# Roll counter
roll_count = 0

# Roll dice function
def roll_dice():
    global roll_count

    dice = random.randint(1, 6)

    result_label.config(
        text=f"{dice_faces[dice]}",
        font=("Arial", 80),
        fg="darkblue"
    )

    total_label.config(
        text=f"Total: {dice}",
        font=("Arial", 18, "bold")
    )

    roll_count += 1

    count_label.config(
        text=f"Roll Count: {roll_count}",
        font=("Arial", 14)
    )

# Reset function
def reset_game():
    global roll_count

    roll_count = 0

    result_label.config(text="⚀")
    total_label.config(text="Total: 0")
    count_label.config(text="Roll Count: 0")

    messagebox.showinfo("Reset", "Game has been reset!")

# Title
title_label = tk.Label(
    root,
    text="Dice Rolling Simulator",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="black"
)

title_label.pack(pady=15)

# Dice display
result_label = tk.Label(
    root,
    text="⚀ ",
    font=("Arial", 80),
    bg="lightblue"
)

result_label.pack()

# Total label
total_label = tk.Label(
    root,
    text="Total: 0",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)

total_label.pack(pady=5)

# Roll count label
count_label = tk.Label(
    root,
    text="Roll Count: 0",
    font=("Arial", 14),
    bg="lightblue"
)

count_label.pack(pady=5)

# Roll button
roll_button = tk.Button(
    root,
    text="Roll Die",
    font=("Arial", 16, "bold"),
    bg="green",
    fg="white",
    padx=20,
    pady=10,
    command=roll_dice
)

roll_button.pack(pady=15)

# Reset button
reset_button = tk.Button(
    root,
    text="Reset",
    font=("Arial", 14, "bold"),
    bg="red",
    fg="white",
    padx=20,
    pady=8,
    command=reset_game
)

reset_button.pack()

# Exit button
exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 14, "bold"),
    bg="black",
    fg="white",
    padx=20,
    pady=8,
    command=root.destroy
)

exit_button.pack(pady=10)

# Run application
root.mainloop()