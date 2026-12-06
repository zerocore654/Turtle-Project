import turtle 
import random

screen= turtle.Screen()
screen.setup(width=600, height=400)
screen.bgcolor("black")

boundary= turtle.Turtle()
boundary.speed(0)
boundary.color("White")
boundary.penup()
boundary.goto(-280,180)
boundary.pendown()


boundary.begin_fill()
boundary.fillcolor("orange")
for i in range(2):
    boundary.forward(530)
    boundary.right(90)
    boundary.forward(350)
    boundary.right(90)
boundary.end_fill()
boundary.hideturtle()

screen.mainloop
