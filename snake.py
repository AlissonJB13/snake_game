import random
from turtle import Turtle

class Snake: 
    INITIAL = [(0,0), (0,20), (0,40),  (0,60)]
    SPEED = 10    
    RIGHT = 0 
    LEFT = 180
    UP = 90
    DOWN = 270
    
    def __init__(self): 
        self.body = []
        self.init_snake()
        self.head = self.body[0]
        
    def move(self):
        for i in range(len(self.body)-1,0,-1):
            new_x, new_y = self.body[i-1].xcor(), self.body[i-1].ycor()
            self.body[i].goto(new_x, new_y)
        self.head.forward(self.SPEED)  
        
    def increase_snake(self):
        self.new_piece(self.body[-1].pos())  
        
    def init_snake(self):
        for pos in self.INITIAL:
            self.new_piece(pos)
        
    def new_piece(self, pos): 
        new_snake = Turtle()
        new_snake.shape("square")
        new_snake.color(random.choice(self.set_colors()))
        new_snake.penup()
        new_snake.goto(pos)
        self.body.append(new_snake)
        
    def set_colors(self):
        colors = ["brown", "blue", "white", "green", "purple", "grey", "cyan"]
        return colors
    
    def move_right(self):
        if self.head.heading() != self.LEFT:
            self.head.setheading(self.RIGHT)
    
    def move_left(self):
        if self.head.heading() != self.RIGHT:
            self.head.setheading(self.LEFT)
            
    def move_up(self):
        if self.head.heading() != self.DOWN:
            self.head.setheading(self.UP)
            
    def move_down(self):
        if self.head.heading() != self.UP:
            self.head.setheading(self.DOWN)