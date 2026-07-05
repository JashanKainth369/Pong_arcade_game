from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.l_score, align="center", font=("Courier New", 60, "bold"))
        self.goto(100, 200)
        self.write(self.r_score, align="center", font=("Courier New", 60, "bold"))

    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()

    def game_over(self, winner):
        self.goto(0, 0)
        self.write(f"{winner} Wins!", align="center", font=("Courier New", 40, "bold"))
        self.goto(0, -40)
        self.write("Click to restart", align="center", font=("Courier New", 20, "normal"))