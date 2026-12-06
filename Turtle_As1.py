
import turtle

# The screen
screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor("black")
screen.title("My Shape Gallery")

# Our drawing turtle
pen = turtle.Turtle()
pen.shape("turtle")
pen.pensize(4)

# Shape 1: Square (red)
pen.color("red")
pen.penup()
pen.goto(-380, 60)
pen.pendown()

for i in range(4):
    pen.forward(110)
    pen.left(90)


# Shape 2: Triangle (yellow)
pen.color("yellow")
pen.penup()
pen.goto(-190, 60)
pen.pendown()

for i in range(3):
    pen.forward(130)
    pen.left(120)


# Shape 3: Rectangle (lightgreen)
pen.color("lightgreen")
pen.penup()
pen.goto(20, 60)
pen.pendown()

for i in range(2):
    pen.forward(180)
    pen.left(90)    
    pen.forward(100)
    pen.left(90)


# Shape 4: Pentagon (deepskyblue)
pen.color("deepskyblue")
pen.penup()
pen.goto(280, 60)
pen.pendown()

for i in range(5):
    pen.forward(80)
    pen.left(72)


# Shape 5: Hexagon (orange)
pen.color("orange")
pen.penup()
pen.goto(-350, -230)
pen.pendown()

for i in range(6):
    pen.forward(70)
    pen.left(60)


# Shape 6: Star (gold)
pen.color("gold")
pen.penup()
pen.goto(-170, -130)
pen.pendown()

for i in range(5):
    pen.forward(160)
    pen.right(144)


# Shape 7: House (violet)
# Draw the square
pen.color("violet")
pen.penup()
pen.goto(130, -240)
pen.pendown()

for i in range(4):
    pen.forward(120)
    pen.left(90)

# Draw the triangle roof
pen.penup()
pen.goto(130, -120)
pen.pendown()

for i in range(3):
    pen.forward(120)
    pen.left(120)


screen.mainloop()
