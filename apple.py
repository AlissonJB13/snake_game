import random
from turtle import Turtle

class Apple(Turtle):
    def __init__(self):
        super(Apple, self).__init__()
        self.color("red")
        self.shape("circle")
        self.penup()
        self.shapesize(0.6)
        self.new_apple()
    
    def new_apple(self): 
        x,y = random.randint(-280, 280), random.randint(-280, 280)
        self.goto(x,y)