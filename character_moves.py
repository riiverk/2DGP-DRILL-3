from pico2d import *

open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

def move_top():
    print('Moving top')
    for x in range(750, 50, -5):
        draw_boy(x, 550)
    pass


def move_right():
    print('Moving right')
    for y in range(90,550, 5):
        draw_boy(750, y)
    pass

def move_left():
    print('Moving left')
    for y in range(550, 90, -5):
        draw_boy(50, y)
    pass


def move_right_bottom():
    print('Move Right Bottom')
    for x in range(400, 750, 5):
        draw_boy(x, 90)
    pass


def move_left_bottom():
    print('Move Left Bottom')
    for x in range(50, 400, 5):
        draw_boy(x, 90)
    pass


def move_rectangle():
    print('Move Rectangle')
    move_right_bottom()
    move_right()
    move_top()
    move_left()
    move_left_bottom()
    pass


def move_circle():
    print('Move Circle')
    r = 230
    for deg in range(270,-90, -1):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 320
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    grass.draw_now(400,30)
    boy.draw_now(x, y)
    delay(0.1)


def move_diagonal_up():
    print('Move Diagonal Up')
    for x in range (650, 400, -5):
        y = (650 - x) * math.sqrt(3) + 90
        draw_boy(x, y)
    pass

def move_diagonal_down():
    print('Move Diagonal Down')
    for x in range (400, 150, -5):
        y = (x - 150) * math.sqrt(3) + 90
        draw_boy(x, y)
    pass


def move_right_bottom_t():
    print('Move Right Bottom')
    for x in range(400, 650, 5):
        draw_boy(x, 90)
    pass


def move_left_bottom_t():
    print('Move Left Bottom')
    for x in range(150, 400, 5):
        draw_boy(x, 90)
    pass


def move_triangle():
    print('Move Triangle')
    move_right_bottom_t()
    move_diagonal_up()
    move_diagonal_down()
    move_left_bottom_t()
    pass


while True:
    move_triangle()
    move_circle()
    move_rectangle()
    pass


close_canvas()
