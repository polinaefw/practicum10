import turtle

def draw_triangle(x1, y1, x2, y2, x3, y3, color):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.goto(x2, y2)
    turtle.goto(x3, y3)
    turtle.goto(x1, y1)
    turtle.end_fill()

def draw_square_backslash(x, y, size, color_left, color_right):
    """Диагональ \\"""
    x1, y1 = x, y
    x2, y2 = x + size, y
    x3, y3 = x + size, y + size
    x4, y4 = x, y + size
    draw_triangle(x4, y4, x1, y1, x2, y2, color_left)
    draw_triangle(x4, y4, x3, y3, x2, y2, color_right)


def draw_square_slash(x, y, size, color_left, color_right):
    """Диагональ /"""
    x1, y1 = x, y
    x2, y2 = x + size, y
    x3, y3 = x + size, y + size
    x4, y4 = x, y + size
    draw_triangle(x3, y3, x2, y2, x1, y1, color_left)
    draw_triangle(x3, y3, x4, y4, x1, y1, color_right)


dark = 'navy'
medium = 'dodger blue'
light = 'light sky blue'

pattern1 = [
    [(medium, dark), (dark, medium), (medium, light)],
    [(light, medium), (medium, dark), (dark, medium)],
    [(medium, light), (light, medium), (medium, dark)],
]

pattern2 = [
    [(light, medium), (medium, dark), (dark, medium)],
    [(medium, dark), (dark, medium), (medium, light)],
    [(dark, medium), (medium, light), (light, medium)],
]

pattern3 = [
    [(medium, light), (light, medium), (medium, dark)],
    [(light, medium), (medium, dark), (dark, medium)],
    [(medium, dark), (dark, medium), (medium, light)],
]

pattern4 = [
    [(dark, medium), (medium, light), (light, medium)],
    [(medium, dark), (dark, medium), (medium, light)],
    [(light, medium), (medium, dark), (dark, medium)],
]

grid = [[None] * 6 for _ in range(6)]

for r in range(3):
    for c in range(3):
        a, b = pattern1[r][c]
        grid[r][c] = ('/', b, a)

for r in range(3):
    for c in range(3, 6):
        a, b = pattern2[r][c - 3]
        grid[r][c] = ('\\', a, b)

for r in range(3, 6):
    for c in range(3):
        a, b = pattern3[r - 3][c]
        grid[r][c] = ('\\', a, b)

for r in range(3, 6):
    for c in range(3, 6):
        a, b = pattern4[r - 3][c - 3]
        grid[r][c] = ('/', b, a)

turtle.speed(0)
turtle.pensize(1)

size = 60
start_x = -180
start_y = -180

for r in range(6):
    for c in range(6):
        x = start_x + c * size
        y = start_y + r * size
        diag, col1, col2 = grid[r][c]
        if diag == '\\':
            draw_square_backslash(x, y, size, col1, col2)
        else:
            draw_square_slash(x, y, size, col1, col2)

turtle.hideturtle()
turtle.done()