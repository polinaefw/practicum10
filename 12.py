import turtle


def draw_square(x, y, size, color):
    """Рисует квадрат"""
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(4):
        turtle.forward(size)
        turtle.left(90)
    turtle.end_fill()


def draw_triangle(x, y, size, color):
    """Рисует треугольник"""
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(size)
        turtle.left(120)
    turtle.end_fill()


def draw_hexagon(x, y, size, color):
    """Рисует шестиугольник"""
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(6):
        turtle.forward(size)
        turtle.left(60)
    turtle.end_fill()


def draw_ornament():
    turtle.speed(0)
    turtle.pensize(1)

    start_x = -450
    y = 0
    spacing = 55
    size = 40

    pattern = [
        (draw_square, 'red'),
        (draw_triangle, 'blue'),
        (draw_hexagon, 'green'),
        (draw_triangle, 'cyan'),
        (draw_square, 'yellow'),
        (draw_triangle, 'purple'),
        (draw_hexagon, 'orange'),
        (draw_triangle, 'pink'),
    ]

    for i in range(16):
        x = start_x + i * spacing
        pattern_index = i % len(pattern)
        shape_func, color = pattern[pattern_index]
        shape_func(x, y, size, color)

    turtle.hideturtle()
    turtle.done()


draw_ornament()
