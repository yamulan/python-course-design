import turtle as t


def my_goto(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_circle(x, y, radius, fill_color, outline_color="#1f1f1f", pensize=2):
    my_goto(x, y - radius)
    t.pencolor(outline_color)
    t.pensize(pensize)
    t.fillcolor(fill_color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


def draw_pants():
    # Calções amarelos
    my_goto(-80, -30)
    t.pencolor("#1f1f1f")
    t.pensize(2.5)
    t.fillcolor("#f7d633")
    t.begin_fill()
    t.goto(80, -30)
    t.goto(95, -105)
    t.goto(15, -105)
    t.goto(0, -78)
    t.goto(-15, -105)
    t.goto(-95, -105)
    t.goto(-80, -30)
    t.end_fill()


def draw_shirt():
    # Camisola vermelha
    my_goto(-70, 20)
    t.pencolor("#1f1f1f")
    t.pensize(2.5)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(70, 20)
    t.goto(85, -35)
    t.goto(-85, -35)
    t.goto(-70, 20)
    t.end_fill()

    # Braço direito levantado
    my_goto(65, 10)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(135, 95)
    t.goto(112, 112)
    t.goto(52, -5)
    t.goto(65, 10)
    t.end_fill()

    # Mão direita (tom de pele)
    draw_circle(128, 112, 18, "#f4b896")

    # Braço esquerdo na cintura
    my_goto(-65, 10)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(-118, -12)
    t.goto(-102, -32)
    t.goto(-55, -18)
    t.goto(-65, 10)
    t.end_fill()


def draw_legs_and_shoes():
    # Pernas (pele + meia branca + sapato amarelo)
    for offset in (-45, 45):
        # Perna
        my_goto(offset - 16, -105)
        t.fillcolor("#f4b896")
        t.begin_fill()
        t.goto(offset + 16, -105)
        t.goto(offset + 16, -155)
        t.goto(offset - 16, -155)
        t.goto(offset - 16, -105)
        t.end_fill()

        # Meia branca
        my_goto(offset - 17, -135)
        t.fillcolor("#ffffff")
        t.begin_fill()
        t.goto(offset + 17, -135)
        t.goto(offset + 17, -162)
        t.goto(offset - 17, -162)
        t.goto(offset - 17, -135)
        t.end_fill()

        # Sapato amarelo
        my_goto(offset - 22, -162)
        t.fillcolor("#f2c929")
        t.begin_fill()
        t.goto(offset + 28, -162)
        t.goto(offset + 34, -180)
        t.goto(offset - 28, -180)
        t.goto(offset - 22, -162)
        t.end_fill()


def draw_head():
    # Cabeça / rosto inclinado (base simples)
    t.pencolor("#1f1f1f")
    t.pensize(2.5)
    t.fillcolor("#f4b896")
    my_goto(-95, 45)
    t.begin_fill()
    t.setheading(75)
    t.circle(-110, 190)
    t.goto(105, 35)
    t.goto(-95, 45)
    t.end_fill()
    t.setheading(0)

    # Cabelo preto no topo
    my_goto(-88, 92)
    t.fillcolor("#141414")
    t.begin_fill()
    t.setheading(65)
    t.circle(-98, 125)
    t.goto(65, 118)
    t.goto(-88, 92)
    t.end_fill()
    t.setheading(0)

    # Olhos
    draw_circle(-22, 85, 22, "#141414")
    draw_circle(-17, 90, 6, "#ffffff")

    draw_circle(55, 80, 22, "#141414")
    draw_circle(60, 85, 6, "#ffffff")

    # Sobrancelhas grossas
    t.pensize(10)
    t.pencolor("#141414")
    my_goto(-48, 118)
    t.goto(-8, 130)
    t.goto(8, 116)

    my_goto(32, 115)
    t.goto(72, 126)
    t.goto(88, 112)

    # Boca aberta
    my_goto(32, 48)
    t.pensize(2.5)
    t.pencolor("#1f1f1f")
    t.fillcolor("#7c3f4c")
    t.begin_fill()
    t.setheading(-70)
    t.circle(20, 360)
    t.end_fill()
    t.setheading(0)


def main():
    screen = t.Screen()
    screen.setup(width=600, height=600)
    screen.title("Shin-chan - Turtle")
    t.tracer(False)

    draw_pants()
    draw_legs_and_shoes()
    draw_shirt()
    draw_head()

    t.tracer(True)
    t.hideturtle()
    t.done()


if __name__ == "__main__":
    main()
