

import tkinter as tk

game_window=tk.Tk()
game_window.title("game")
game_window.configure(bg="#e8eef7")
game_window.geometry("1000x700")

fight = tk.Button(
    game_window, text="fight",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
)
fight.pack(pady=250)

game_window.mainloop()
