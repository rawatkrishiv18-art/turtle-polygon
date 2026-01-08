import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(width=300, height=400)
polygon = turtle.Turtle()
polygon.color("black")
num_sides = 6
side_length = 70
angle = 360 / num_sides
for _ in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)