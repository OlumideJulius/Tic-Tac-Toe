import turtle
pen=turtle.Turtle()
pen.shape('triangle')
pen.speed(3)
pen.color('yellow')
pen.begin_fill()

for i in range(4):
    pen.forward(60)
    pen.right(90)
pen.done()
pen.end_fill()
pen.color('blue')
pen.begin_fill()
for i in range(3):
    pen.forward(60)
    pen.left(120)
pen.done()

pen.end_fill()
pen.penup()
pen.goto(30,-30)
pen.pendown()
pen.color('red')
pen.begin_fill()
pen.circle(10)
pen.end_fill()
pen.penup()

pen.color('green')
pen.goto(30,-80)
pen.write("my sweet home!", None, "center", "16pt bold")
pen.goto(30,-120)
pen.color('brown')