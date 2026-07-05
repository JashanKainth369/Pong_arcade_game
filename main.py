from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
import time
from scoreBoard import ScoreBoard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title('Pong Game')
screen.tracer(0)

# --- Border ---
border = Turtle()
border.hideturtle()
border.color("cyan")
border.penup()
border.goto(-390, 290)
border.pendown()
border.pensize(3)
for _ in range(2):
    border.forward(780)
    border.right(90)
    border.forward(580)
    border.right(90)

# --- Center dashed line ---
line = Turtle()
line.hideturtle()
line.color("gray")
line.penup()
line.goto(0, 280)
line.setheading(270)
for _ in range(15):
    line.pendown()
    line.forward(20)
    line.penup()
    line.forward(20)

ball = Ball()
scoreboard = ScoreBoard()
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

# --- Ball trail ---
trail_turtle = Turtle()
trail_turtle.hideturtle()
trail_turtle.penup()
trail_turtle.shape("circle")
trail_turtle.shapesize(0.5)
trail_stamps = []

def add_trail():
    trail_turtle.color(ball.color()[0])
    trail_turtle.goto(ball.xcor(), ball.ycor())
    stamp_id = trail_turtle.stamp()
    trail_stamps.append(stamp_id)
    if len(trail_stamps) > 6:
        old = trail_stamps.pop(0)
        trail_turtle.clearstamp(old)

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

def flash_paddle(paddle):
    paddle.flash()
    screen.update()
    time.sleep(0.05)
    paddle.unflash()

def countdown():
    counter_turtle = Turtle()
    counter_turtle.hideturtle()
    counter_turtle.color("white")
    counter_turtle.penup()
    for i in ["3", "2", "1", "GO!"]:
        counter_turtle.clear()
        counter_turtle.goto(0, 0)
        counter_turtle.write(i, align="center", font=("Courier New", 40, "bold"))
        screen.update()
        time.sleep(0.5)
    counter_turtle.clear()

WINNING_SCORE = 5
countdown()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    add_trail()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 and ball.x_move > 0:
        ball.bounce_x()
        flash_paddle(r_paddle)

    if ball.distance(l_paddle) < 50 and ball.xcor() < -320 and ball.x_move < 0:
        ball.bounce_x()
        flash_paddle(l_paddle)

    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()
        countdown()

    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()
        countdown()

    if scoreboard.l_score >= WINNING_SCORE:
        scoreboard.game_over("Player 1 (Left)")
        game_is_on = False

    if scoreboard.r_score >= WINNING_SCORE:
        scoreboard.game_over("Player 2 (Right)")
        game_is_on = False

screen.exitonclick()