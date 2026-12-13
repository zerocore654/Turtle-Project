#python3 Turtle_As2.py

import turtle
import random

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.title("Snake Game - Part 1")
screen.bgcolor("khaki")

boundary = turtle.Turtle()
boundary.speed(0)
boundary.penup()
boundary.goto(-250, 250)
boundary.pendown()
boundary.pensize(3)
boundary.color("black", "lightgreen")
boundary.begin_fill()

for i in range(4):
    boundary.forward(500)
    boundary.right(90)

boundary.end_fill()
boundary.hideturtle()

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(0, 260)
pen.write("Score: 0", align="center",
          font=("Arial", 18, "bold"))

snake = turtle.Turtle()
snake.shape("square")
snake.color("red")
snake.penup()
snake.goto(0, 0)
snake.setheading(0)

n_food = 10
food_list = []

for i in range(n_food):
    food = turtle.Turtle()
    food.speed(0)
    food.shape("square")
    food.color("blue")
    food.penup()

    x = random.randint(-230, 230)
    y = random.randint(-230, 230)

    food.goto(x, y)
    food_list.append(food)

n_obstacles = 5
obstacle_list = []

while len(obstacle_list) < n_obstacles:
    obstacle = turtle.Turtle()
    obstacle.speed(0)
    obstacle.shape("square")
    obstacle.shapesize(1.5, 1.5)
    obstacle.color("black", "dimgray")
    obstacle.penup()

    x = random.randint(-230, 230)
    y = random.randint(-230, 230)

    if abs(x) < 60 and abs(y) < 60:
        obstacle.hideturtle()
        continue

    obstacle.goto(x, y)
    obstacle_list.append(obstacle)

print("Food:", len(food_list),
      "Obstacles:", len(obstacle_list))

screen.mainloop()
