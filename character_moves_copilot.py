from pico2d import *
import math

open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

def draw_scene(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)  # grass 위치를 (400, 30)으로 수정
    boy.draw_now(x, y)
    delay(0.01)

# 시계 방향으로 사각형 운동
def move_rectangle():
    # 시작점(400,90)에서 오른쪽으로
    for x in range(400, 750, 5):
        draw_scene(x, 90)

    # 오른쪽에서 위로
    for y in range(90, 550, 5):
        draw_scene(750, y)

    # 위에서 왼쪽으로
    for x in range(750, 50, -5):
        draw_scene(x, 550)

    # 왼쪽에서 아래로
    for y in range(550, 90, -5):
        draw_scene(50, y)

    # 아래에서 시작점으로
    for x in range(50, 400, 5):
        draw_scene(x, 90)

def move_triangle():
    # 삼각형의 세 꼭지점: (400,90), (750,550), (50,550)
    # 첫 번째 변: (400,90) -> (750,550)
    for i in range(100):
        t = i / 100
        x = (1-t)*400 + t*750
        y = (1-t)*90 + t*550
        draw_scene(x, y)

    # 두 번째 변: (750,550) -> (50,550)
    for i in range(100):
        t = i / 100
        x = (1-t)*750 + t*50
        y = 550
        draw_scene(x, y)

    # 세 번째 변: (50,550) -> (400,90)
    for i in range(100):
        t = i / 100
        x = (1-t)*50 + t*400
        y = (1-t)*550 + t*90
        draw_scene(x, y)

def move_circle():
    cx, cy = 400, 300  # 원의 중심
    r = 200  # 반지움
    # 시계 방향으로 원운동 (360도에서 0도로)
    for deg in range(360, 0, -1):
        x = cx + r * math.cos(math.radians(deg))
        y = cy + r * math.sin(math.radians(deg))
        draw_scene(x, y)

while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()
