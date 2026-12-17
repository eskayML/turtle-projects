import turtle

# Set up the screen
screen = turtle.Screen()
screen.title("Fibonacci Spiral")
screen.bgcolor("white")
screen.setup(800, 700)
screen.colormode(255)

# Set up a turtle
t = turtle.Turtle()
t.speed(3)
t.pensize(4)

# Set up Fibonacci sequence (The next number is the sum of the previous two numbers)
fibonacci = [1, 1]

for i in range(10):
    fibonacci.append(fibonacci[-1] + fibonacci[-2])

# Starting and ending colours (RGB)
start_color = (15, 55, 145)
end_color = (110, 205, 255)

# Draw the spiral
for i, radius in enumerate(fibonacci):

    # Calculate colour transition
    ratio = i / (len(fibonacci) - 1)

    red = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
    green = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
    blue = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)

    t.pencolor(red, green, blue)

    # Draw a quarter circle
    t.circle(radius * 3, 90)

screen.exitonclick()