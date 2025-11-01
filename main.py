import turtle as turtle

# Select a color for your shape.
turtle.pencolor("blue")

# Write code to move the pen forward 100 pixels.
# Rotate right 60 degrees.
# Repeat steps 4-5 five more times to create a hexagon.
for i in range(6):
    turtle.forward(100)
    turtle.right(60)
turtle.left(90)
turtle.penup()
turtle.forward(100)

# Create a square
turtle.pendown()
turtle.pencolor("red")
for i in range(4):
    turtle.forward(100)
    turtle.right(90)
turtle.penup()
turtle.left(90)
turtle.forward(100)

# Star
turtle.pendown()
turtle.pencolor("silver")
for i in range(5):
    turtle.forward(110)
    turtle.right(216)
turtle.reset()
