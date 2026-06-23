import random
import turtle

# Set up the screen window
window = turtle.Screen()
window.bgcolor("white")
window.title("Looping Spiral Animation")

# Create visible turtle objects
turtle1 = turtle.Turtle()
turtle1.shapesize(0.8)
turtle1.color("black")

turtle2 = turtle.Turtle()
turtle2.shapesize(0.8)
turtle2.color("gray")

colors = ["red", "blue", "green", "purple", "orange", "red", "brown", "pink", "cyan", "magenta", "yellow", "lime", "teal", "navy", "maroon"]


def draw_spiral(a_turtle, turn_angle=24, steps=120, growth=0.8):
    for i in range(steps):
        a_turtle.forward(growth * i + 0.5)
        a_turtle.right(turn_angle)


def animate(step=0):
    turtle1.clear()
    turtle2.clear()

    turtle1.penup()
    turtle1.home()
    turtle1.pendown()
    turtle1.speed(0)

    turtle2.penup()
    turtle2.home()
    turtle2.pendown()
    turtle2.speed(0)

    size1 = random.uniform(0.7, 1.4)
    size2 = random.uniform(0.7, 1.4)
    turtle1.turtlesize(size1)
    turtle2.turtlesize(size2)

    color = colors[step % len(colors)]
    turtle1.color(color)
    turtle2.color(colors[(step + 2) % len(colors)])

    growth1 = random.uniform(1.2, 2.2)
    growth2 = random.uniform(1.2, 2.2)
    draw_spiral(turtle1, turn_angle=24 + (step % 6), steps=90, growth=growth1)
    draw_spiral(turtle2, turn_angle=-(24 + (step % 6)), steps=90, growth=growth2)
    window.update()

    next_step = (step + 1) % 60
    window.ontimer(lambda: animate(next_step), 3000)


window.tracer(0)
animate()
window.mainloop()
