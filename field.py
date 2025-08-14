from turtle import Turtle

class Field(Turtle): 
    def __init__(self):
        super(Field, self).__init__()
        self.penup()
        self.pensize(4)
        self.goto(285,285)
        self.pendown()
        self.goto(285,-285)
        self.goto(-285,-285)
        self.goto(-285,285)
        self.goto(285,285)
        self.hideturtle()