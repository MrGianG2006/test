import turtle

t = turtle.Turtle()

t.color("green","brown")
t.begin_fill()
t.speed(1)
def draw_triangle(t,size):
    t.circle(size)
    t.end_fill()
    turtle.done()
    
if __name__=="__main__":
    length = int(input("Enter size: "))
    draw_triangle(t,length)
