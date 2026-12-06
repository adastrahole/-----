"""分形樱花树 —— Python turtle 作图

运行：python sakura_tree.py
"""

import random
import turtle as t

random.seed(7)

screen = t.Screen()
screen.setup(960, 720)
screen.bgcolor("#111022")
screen.title("Sakura Tree - turtle")

# 关闭逐帧动画，画完统一刷新，速度更快
t.tracer(0)

pen = t.Turtle(visible=False)
pen.speed(0)
pen.left(90)
pen.penup()
pen.goto(0, -330)
pen.pendown()


def petal(x, y, radius):
    """画一朵五瓣小花"""
    pen.penup()
    pen.goto(x, y)
    pen.setheading(0)
    pen.pendown()
    pen.fillcolor(random.choice(["#ff8fb1", "#ffb3c8", "#ffd1dc", "#ff7aa2"]))
    pen.begin_fill()
    for _ in range(5):
        pen.circle(radius, 72)
        pen.left(72)
    pen.end_fill()
    pen.penup()


def branch(length, depth):
    """递归画树枝，末端开花"""
    if depth <= 0:
        petal(pen.xcor(), pen.ycor(), random.uniform(3, 7))
        return

    pen.pensize(max(1, depth * 1.05))
    pen.pencolor("#6b4a3a" if depth > 3 else "#8b6b52")
    pen.forward(length)

    angle = random.uniform(18, 30)
    for sign in (-1, 1):
        pen.right(sign * angle)
        branch(length * random.uniform(0.68, 0.78), depth - 1)
        pen.left(sign * angle)


# 树干
pen.pensize(14)
pen.pencolor("#5c4033")
pen.forward(100)

# 树冠
branch(130, 8)

# 飘落的花瓣
for _ in range(60):
    petal(
        random.uniform(-440, 440),
        random.uniform(-330, 180),
        random.uniform(2, 5),
    )

t.update()
t.done()
