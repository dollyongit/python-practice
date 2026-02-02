from turtle import Turtle
class Paddles(Turtle):
    def __init__(self,position):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=1,stretch_len=5)
        self.position=position
        self.setheading(90)
        self.penup()
        self.goto(position)
    def up(self):
        self.forward(20)
    def down(self):
        self.backward(20)


