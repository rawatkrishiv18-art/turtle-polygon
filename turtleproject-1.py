import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(width=300, height=400)
polygon = turtle.Turtle()
polygon.color("black")
polygon.forward(100)

polygon.left(120)
polygon.forward(100)

polygon.left(120)
polygon.forward(100)

polygon.penup()
polygon.right(150)
polygon.forward(50)

polygon.pendown()
polygon.right(90)
polygon.forward(100)

polygon.right(120)
polygon.forward(100)

polygon.right(120)
polygon.forward(100)

turtle.done()
