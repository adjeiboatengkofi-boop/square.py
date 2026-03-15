import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(500)
square=turtle.Turtle()
num_sides=4
side_length=100
angle=360.0/num_sides
for i in range(num_sides):
    square.forward(side_length)
    square.right(angle)
turtle.done()