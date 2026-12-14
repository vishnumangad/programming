from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
    def game_over(self):
        self.color("black")
        self.penup()
        self.write("Game over!", align='center',font=(FONT))
    
