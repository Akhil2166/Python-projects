import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x350")
        self.root.config(bg="#1b1b1b")

        self.secret_number = None
        self.attempts_left = 0
        self.range_min = 1
        self.range_max = 20

        self.title_label = tk.Label(root, text="Number Guessing Game", font=("Arial", 18, "bold"), fg="white", bg="#1b1b1b")
        self.title_label.pack(pady=10)

        tk.Label(root, text="Choose Difficulty:", fg="white", bg="#1b1b1b").pack()

        self.difficulty = tk.StringVar(value="easy")
        difficulties = [("Easy (1-20)", "easy"), ("Medium (1-100)", "medium"), ("Hard (1-1000)", "hard")]
        
        for text, value in difficulties:
            tk.Radiobutton(root, text=text, variable=self.difficulty, value=value, bg="#1b1b1b", fg="white").pack(anchor="w", padx=50)

        self.start_button = tk.Button(root, text="Start Game", command=self.start_game, width=15, bg="#FF9500")
        self.start_button.pack(pady=10)

        self.info_label = tk.Label(root, text="", font=("Arial", 12), fg="white", bg="#1b1b1b")
        self.info_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 12), width=10)
        self.entry.pack()
        
        self.check_button = tk.Button(root, text="Check Guess", command=self.check_guess, state="disabled", width=12)
        self.check_button.pack(pady=10)

        self.result_label = tk.Label(root, text="", fg="white", bg="#1b1b1b")
        self.result_label.pack(pady=5)

        self.restart_button = tk.Button(root, text="Restart", command=self.restart, state="disabled", bg="#333", fg="white")
        self.restart_button.pack(pady=10)

    def start_game(self):
        diff = self.difficulty.get()
        if diff == "easy":
            self.range_min, self.range_max, self.attempts_left = 1, 20, 6
        elif diff == "medium":
            self.range_min, self.range_max, self.attempts_left = 1, 100, 7
        else:
            self.range_min, self.range_max, self.attempts_left = 1, 1000, 10

        self.secret_number = random.randint(self.range_min, self.range_max)
        self.info_label.config(text=f"Guess a number between {self.range_min} and {self.range_max}")
        self.check_button.config(state="normal")
        self.restart_button.config(state="disabled")
        self.result_label.config(text="")
        self.entry.delete(0, tk.END)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            messagebox.showwarning("Invalid Input", "Enter a valid number.")
            return

        if guess < self.range_min or guess > self.range_max:
            self.result_label.config(text=f"Enter within {self.range_min} - {self.range_max}", fg="red")
            return

        self.attempts_left -= 1

        if guess == self.secret_number:
            messagebox.showinfo("Victory", f"Correct! The number was {self.secret_number}.")
            self.game_over()
            return
        
        hint = "Higher" if guess < self.secret_number else "Lower"
        self.result_label.config(text=f"Try {hint}. Attempts left: {self.attempts_left}", fg="yellow")
        self.entry.delete(0, tk.END)

        if self.attempts_left <= 0:
            messagebox.showinfo("Game Over", f"You lost. The number was {self.secret_number}.")
            self.game_over()

    def game_over(self):
        self.check_button.config(state="disabled")
        self.restart_button.config(state="normal")

    def restart(self):
        self.start_game()


if __name__ == "__main__":
    root = tk.Tk()
    NumberGuessingGame(root)
    root.mainloop()


