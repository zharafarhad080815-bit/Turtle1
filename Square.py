import turtle

turtle.Screen().bgcolor("lightblue") 
turtle.color("red")
turtle.Screen().setup(400, 400)
pen = turtle.Turtle()
for i in range(4):
    pen.forward(100)
    pen.left(90)
turtle.done()