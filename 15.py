import random
import turtle

def setup_screen(width=800, height=600):
    """Настройка экрана для рисования"""
    screen = turtle.Screen()
    screen.setup(width, height)
    screen.bgcolor("black")
    screen.tracer(0)
    return screen


def setup_turtle():
    """Настройка черепашки"""
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    return t


def draw_stars(t, num_stars, width, height):
    """Рисует звёздное небо случайными точками"""
    t.penup()
    t.color("white")

    for _ in range(num_stars):
        x = random.randint(-width // 2, width // 2)
        y = random.randint(height // 4, height // 2)
        t.goto(x, y)
        t.dot(random.randint(1, 3))

def draw_building(t, x, y, width, height, color="gray20"):
    """Рисует одно здание"""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()

    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()
    t.penup()


def draw_windows(t, x, y, building_width, building_height, num_floors, windows_per_floor):
    """Рисует случайные светящиеся окна на здании"""
    t.penup()
    t.color("yellow")

    margin_left = building_width // 8
    margin_right = building_width // 8
    margin_top = building_height // 12
    margin_bottom = building_height // 12

    available_width = building_width - margin_left - margin_right
    window_width = available_width // windows_per_floor
    window_height = (building_height - margin_top - margin_bottom) // num_floors

    for floor in range(num_floors):
        for window in range(windows_per_floor):
            if random.random() < 0.7:
                win_x = x + margin_left + window * window_width
                win_y = y + building_height - margin_top - (floor + 1) * window_height
                win_w = window_width // 2
                win_h = window_height // 2

                t.goto(win_x, win_y)
                t.pendown()
                t.color("yellow")
                t.begin_fill()

                for _ in range(2):
                    t.forward(win_w)
                    t.left(90)
                    t.forward(win_h)
                    t.left(90)
                t.end_fill()
                t.penup()


def draw_building_with_windows(t, x, y, width, height, color="gray20", num_floors=None, windows_per_floor=None):
    """Рисует здание с окнами (комбинированная функция)"""
    if num_floors is None:
        num_floors = random.randint(3, 8)
    if windows_per_floor is None:
        windows_per_floor = random.randint(2, 4)

    draw_building(t, x, y, width, height, color)
    draw_windows(t, x, y, width, height, num_floors, windows_per_floor)


def draw_city_skyline(t, num_buildings, width, height):
    """Рисует город со зданиями"""
    building_width = width // num_buildings
    ground_y = -height // 2 + 50

    for i in range(num_buildings):
        building_height = random.randint(50, 250)
        gray_value = random.randint(15, 35)
        color = f"gray{gray_value}"

        x = -width // 2 + i * building_width

        draw_building_with_windows(
            t, x, ground_y,
            building_width, building_height,
            color,
            num_floors = random.randint(3, 7),
            windows_per_floor = random.randint(2, 4)
        )


def draw_moon(t):
    """Рисует луну на небе"""
    t.penup()
    t.goto(300, 250)
    t.pendown()
    t.color("lightgray")
    t.begin_fill()
    t.circle(30)
    t.end_fill()
    t.penup()


def draw_night_cityscape():
    """Главная функция: рисует ночной городской пейзаж"""
    screen = setup_screen(900, 700)
    t = setup_turtle()
    draw_stars(t, 150, 900, 700)
    draw_moon(t)
    draw_city_skyline(t, 18, 900, 700)


draw_night_cityscape()