from turtle import Screen
from field import Field
from snake import Snake
from apple import Apple
from score import Score
import time

screen = Screen()
screen.title("Jogo da cobrina")
screen.setup(600, 620)
screen.tracer(0)
screen.bgcolor("beige")

field = Field()

snake = Snake()

apple = Apple()

score = Score()

screen.listen()
screen.onkey(snake.move_right, "Right")
screen.onkey(snake.move_left, "Left")
screen.onkey(snake.move_up, "Up")
screen.onkey(snake.move_down, "Down")

game_on = True

while game_on: 
    time.sleep(0.1)
    if  snake.head.distance(apple) < 20:
        apple.new_apple()
        snake.increase_snake()
        score.increase_score()    
    
    snake.move()
    
    if snake.head.xcor() > 285 or snake.head.xcor() < -285 or \
        snake.head.ycor() < -285 or snake.head.ycor() > 285:
        score.game_over()
        game_on = False
    
    screen.update()

screen.exitonclick()