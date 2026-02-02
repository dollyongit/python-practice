from turtle import Turtle,Screen
from paddles import Paddles
from ball import Ball
from scoreboard import Scoreboard
import time
screen=Screen()
screen.setup(height=600,width=800)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)
paddle1=Paddles((350,0))
paddle2=Paddles((-350,0))
ball=Ball()
score1=Scoreboard((100,200))
score2=Scoreboard((-100,200))
screen.listen()
screen.onkeypress(fun=paddle1.up,key="Up")
screen.onkeypress(fun=paddle1.down,key="Down")
screen.onkeypress(fun=paddle2.up,key="w")
screen.onkeypress(fun=paddle2.down,key="s")
game_on=True
while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor()>280 or ball.ycor()<-280:
        ball.bounce_y()
    #collision with  paddle
    if paddle1.distance(ball)<50 and ball.xcor()>320 :
        ball.bounce_x()
    if ball.xcor()>380 :
        ball.refresh()
        score2.score_update()
    if ball.xcor() < -380:
        ball.refresh()
        score1.score_update()























screen.exitonclick()