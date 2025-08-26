import turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time


screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)


player_1 = Paddle((350, 0))
player_2 = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player_1.up, "Up")
screen.onkey(player_1.down, "Down")
screen.onkey(player_2.up, "w")
screen.onkey(player_2.down, "s")

while True:
    screen.update()
    ball.move()
    time.sleep(0.01)
    
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    
    if (ball.distance(player_1) < 50 and ball.xcor() > 320) or \
       (ball.distance(player_2) < 50 and ball.xcor() < -320):
        ball.bounce_x()
    
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()
    
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()
    if scoreboard.l_score == 5 or scoreboard.r_score == 5:
        break