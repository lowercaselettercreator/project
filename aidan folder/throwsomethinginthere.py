class enemy():
    def __init__(self, health, atkdamage):
        self.health = health
        self.atkdamage = atkdamage
    def printatk(self):
        print(self.atkdamage)

ball = enemy(100, 5)

ball.printatk()

