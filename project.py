#make game like 3 goblets but the random loot generation is removed, only one enemy spanws at a time, and you can only level stats with no gear or other stuff to code.
import tkinter as tk
class player:
 def init(self):
  self.hp = 100
  self.dmg = 10
  self.maxhp = 100
  self.xp = 0
  def level_hp(self):
   if self.xp >= 100:
    self.maxhp += 10
    self.xp-=100
  def level_dmg(self):
   self.dmg += 1
  def heal(self):
   self.hp=self.maxhp

class enemy():
    def __init__(self, health, atkdamage):
        self.health = health
        self.atkdamage = atkdamage
    def printatk(self):
        print(self.atkdamage)

ball = enemy(100, 5)

   



game_window=tk.Tk()
game_window.title("game")
game_window.configure(bg="#e8eef7")
game_window.geometry("1000x700")

play = tk.Button(
    game_window, text="play",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,)

play.pack(pady=250)

def game():
 

 game_window.mainloop()

