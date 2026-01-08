import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(width=300, height=400)
polygon = turtle.Turtle()
polygon.color("black")
size = 0
while True:
    for i in range(4):
        polygon.forward(1 + size)
        polygon.left(90)
        size = size - 5
    size= size + 1
