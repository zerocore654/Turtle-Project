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

#title
turtle.penup()
turtle.goto(-150,150)
turtle.color("black")
turtle.pendown()
turtle.write("Turtle Race Game", font= ("monospace",20,"bold"))
turtle.hideturtle()

#Player1
p1=turtle.Turtle()
p1.color("red")
p1.shape("turtle")
p1.penup()
p1.goto(-250,100)
p1.pendown()

p2=turtle.Turtle()
p2.color("black")
p2.shape("turtle")
p2.penup()
p2.goto(-250,50)
p2.pendown()

p3=turtle.Turtle()
p3.color("green")
p3.shape("turtle")
p3.penup()
p3.goto(-250,0)
p3.pendown()

p4=turtle.Turtle()
p4.color("blue")
p4.shape("turtle")
p4.penup()
p4.goto(-250,-50)
p4.pendown()

fn= turtle.Turtle()
fn.color("white")
fn.pensize(5)
fn.penup()
fn.goto(200,180)
fn.pendown()
fn.right(90)
fn.forward(350)
fn.hideturtle()


#while loop. (infinte loop) til that condition become true it repeats the instructions inside the loop.
while p1.xcor()<200 and p2.xcor()<200 and p3.xcor()<200 and p4.xcor()<200:
    p1.forward(random.randint(1,3))
    p2.forward(random.randint(1,3))
    p3.forward(random.randint(1,3))
    p4.forward(random.randint(1,3))

if p1.xcor()>p2.xcor() and p1.xcor()>p3.xcor() and p1.xcor()>p4.xcor():
    turtle.penup()
    turtle.goto(-150,-150)
    turtle.write("p1 won the game", font= ("monospace",20,"bold"))
    for i in range(30):
        p1.right(30)

elif p2.xcor()>p1.xcor() and p2.xcor()>p3.xcor() and p2.xcor()>p4.xcor():
    turtle.penup()
    turtle.goto(-150,-150)
    turtle.write("p2 won the game", font= ("monospace",20,"bold"))
    for i in range(30):
            p2.right(30)

elif p3.xcor()>p1.xcor() and p3.xcor()>p2.xcor() and p3.xcor()>p4.xcor():
    turtle.penup()
    turtle.goto(-150,-150)
    turtle.write("p3 won the game", font= ("monospace",20,"bold"))
    for i in range(30):
            p3.right(30)
elif p4.xcor()>p1.xcor() and p4.xcor()>p2.xcor() and p4.xcor()>p3.xcor():
    turtle.penup()
    turtle.goto(-150,-150)
    turtle.write("p4 won the game", font= ("monospace",20,"bold"))
    for i in range(30):
            p4.right(30)
else:
    turtle.write("its a withdraw", font= ("monospace",20,"bold"))




screen.mainloop()
 
