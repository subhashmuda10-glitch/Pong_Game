from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from score import Score
import time

screen= Screen()
screen.bgcolor("black")
screen.setup(width=1000,height=600)
screen.tracer(0)

r_paddle=Paddle((480,0))
l_paddle=Paddle((-490,0))

ball=Ball()
score=Score()

screen.listen()
screen.onkeypress(r_paddle.go_up,"Up")
screen.onkeypress(r_paddle.go_down,"Down")
screen.onkeypress(l_paddle.go_up,"w")
screen.onkeypress(l_paddle.go_down,"s")

game_on=True

while game_on:
    time.sleep(ball.pace)
    screen.update()
    ball.move()

    if ball.ycor()>=290 or ball.ycor()<=-280:
        ball.bounce_y()

    if ball.xcor()==460 and ball.distance(r_paddle)<60 or ball.xcor()==-470 and ball.distance(l_paddle)<60:
        ball.bounce_x()

    if ball.xcor()>480:
        ball.gameover()
        time.sleep(2)
        score.l_increase()

    if ball.xcor()<-490:
        ball.gameover()
        time.sleep(2)
        score.r_increase()



screen.exitonclick()
