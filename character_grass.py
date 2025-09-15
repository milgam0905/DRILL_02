from pico2d import *
import math
open_canvas()

cha = load_image('character.png')
grass = load_image('grass.png')


def rac():
    x = 400
    while (x < 780):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(x, 90)
        x += 3
        delay(0.01)

    y = 90
    while (y < 555):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(x, y)
        y += 3
        delay(0.01)

    while (x > 20):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(x, y)
        x -= 3
        delay(0.01)

    while (y > 90):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(x, y)
        y -= 3
        delay(0.01)

    while (x < 400):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(x, y)
        x += 3
        delay(0.01)


def cir():
    se = -math.pi/2
    while (se > -math.pi/2 - 2*math.pi):
        clear_canvas()
        grass.draw_now(400, 30)
        cha.draw_now(400 + 230 * math.cos(se), 320 + 230 * math.sin(se))
        delay(0.1)
        se -= 0.1


while(1):
    rac()
    cir()



close_canvas()
