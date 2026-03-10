import turtle

screen = turtle.Screen()

star = turtle.Turtle()
star.speed(0)

star.width(10)
star.forward(100)

star.color("pink","red")
star.begin_fill()

message = screen.textinput("WOW","Enter some text")

for i in range(4):
    star.right(144)
    star.forward(100)

star.pencolor("orange")
star.write(message,align="center",font=("Arial",16,"bold"))

star.end_fill()
turtle.done()