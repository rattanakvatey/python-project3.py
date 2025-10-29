import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Yellow Halloween Pumpkin")

# Create the turtle
pumpkin = turtle.Turtle()
pumpkin.speed(8)
pumpkin.pensize(3)

# Draw pumpkin body
pumpkin.color("orange", "yellow")     # outline orange, fill yellow
pumpkin.begin_fill()
pumpkin.circle(100)   # main body
pumpkin.end_fill()

# DRaw pum[kin ridges (curved lines)
pumpkin.penup()
pumpkin.goto(0, 0)
pumpkin.setheading(90)
pumpkin.pendown()
pumpkin.color("orange")
for angle in [-60, -30, 0, 30, 60]:
    pumpkin.penup()
    pumpkin.goto(0, 0)
    pumpkin.setheading(90 + angle)
    pumpkin.pendown()
    pumpkin.circle(100, 100)

# Draw stem
pumpkin.penup()
pumpkin.goto(-15, 100)
pumpkin.color("brown" , "green")
pumpkin.setheading(90)
pumpkin.pendown()
pumpkin.begin_fill()
for _ in range(2):
    pumpkin.forward(30)
    pumpkin.right(90)
    pumpkin.forward(30)
    pumpkin.right(90)
pumpkin.end_fill()

#Draw left eye
pumpkin.penup()
pumpkin.goto(-40, 50)
pumpkin.color("black")
pumpkin.begin_fill()
pumpkin.setheading(0)
for _ in range(3):
    pumpkin.forward(25)
    pumpkin.left(120)
pumpkin.end_fill()

# Draw right eye
pumpkin.penup()
pumpkin.goto(20, 50)
pumpkin.begin_fill()
for _ in range(3):
    pumpkin.forward(25)
    pumpkin.left(120)
pumpkin.end_fill()

# Draw nose
pumpkin.penup()
pumpkin.goto(-10, 20)
pumpkin.begin_fill()
for _ in range(3):
    pumpkin.forward(20)
    pumpkin.left(120)
pumpkin.end_fill()

#Draw jagged mouth
pumpkin.penup()
pumpkin.goto(-60, -20)
pumpkin.pendown()
pumpkin.begin_fill()
pumpkin.setheading(-60)
for i in range(6):
    pumpkin.forward(20)
    pumpkin.left(120)
    pumpkin.forward(20)
    pumpkin.right(120)
pumpkin.goto(60, -20)
pumpkin.goto(-60, -20)
pumpkin.end_fill()

# Add text
pumpkin.penup()
pumpkin.goto(-90, -150)
pumpkin.color("orange")
pumpkin.write("Happy Halloween! Pumpkin", font=("Arial", 18, "bold"))

#Hide turtle and finish
pumpkin.hideturtle()
turtle.done()