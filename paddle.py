from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.speed(5)
        self.penup()
        self.goto(position)

    def up(self):
        if self.ycor() < 240:
            self.sety(self.ycor() + 80)
            self.sety(min(self.ycor(), 240))

    def down(self):
        if self.ycor() > -240:
            self.sety(self.ycor() - 80)
            self.sety(max(self.ycor(), -240))