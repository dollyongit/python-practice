from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self,position):
        super().__init__()
        self.color("green")
        self.score=0
        self.hideturtle()
        self.penup()
        self.position = position
        self.goto(position)
        self.write(f"Score:{self.score}",align="center",move=False,font=("Arial",10,"normal"))

    def score_update(self):
        self.score+=1
        self.clear()
        self.write(f"Score:{self.score}",align="center",move=False,font=("Arial",10,"normal"))
