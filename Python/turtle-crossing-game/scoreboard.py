from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.level=1
        self.update_scoreboard()
    def increase_level(self):
        self.level += 1
        self.clear()
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.goto(-230,230)
        self.write(f"Level: {self.level}",align="left",font=("Arial", 15, "normal"))
    def game_over(self):
        self.color("black")
        self.goto(0,0)
        self.penup()
        self.write("Game over!", align='center',font=(FONT))

    
