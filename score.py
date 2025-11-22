from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.r = 0
        self.l = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(x=0, y=250)
        self.speed("fastest")
        self.write(f"{self.l}   {self.r}", align="center", font=("Aerial", 32, "normal"))

    def r_increase(self):
        self.clear()
        self.r += 1
        self.write(f"{self.l}   {self.r}", align="center", font=("Aerial", 32, "normal"))

    def l_increase(self):
        self.clear()
        self.l += 1
        self.write(f"{self.l}   {self.r}", align="center", font=("Aerial", 32, "normal"))
