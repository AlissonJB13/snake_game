from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super(Score, self).__init__()
        self.penup()
        self.goto(0,285)
        self.score = 0
        self.hideturtle()
        self.score_display()
        
    def increase_score(self):
        self.score += 10
        self.score_display()
    
    def score_display(self):
        self.clear()
        self.write(f'Score: \n {self.score}', align="center", font=("arial", 12, "bold")) 
    
    def game_over(self):
        self.penup()
        self.goto(0,0)
        self.write(f'Game Over', align="center", font=("arial", 40, "bold")) 