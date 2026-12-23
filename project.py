#make game like 3 goblets but the random loot generation is removed, only one enemy spanws at a time, and you can only level stats with no gear or other stuff to code.

import tkinter as tk

player_hp=100


game_window=tk.Tk()
game_window.title("game")
game_window.configure(bg="#e8eef7")
game_window.geometry("1000x700")

play = tk.Button(
    game_window, text="play",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
)
play.pack(pady=250)




game_window.mainloop()

