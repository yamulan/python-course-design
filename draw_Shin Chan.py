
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


def draw_oval(cx, cy, rx, ry, fill_color, outline_color="#1f1f1f", pensize=2.5, steps=60):
    import math

    t.pencolor(outline_color)
    t.pensize(pensize)
    t.fillcolor(fill_color)
    my_goto(cx + rx, cy)
    t.begin_fill()
    for i in range(1, steps + 1):
        angle = (2 * math.pi * i) / steps
        x = cx + rx * math.cos(angle)
        y = cy + ry * math.sin(angle)
        t.goto(x, y)
    t.end_fill()


def draw_pants():
    # Calções amarelos
    my_goto(-72, -35)
    t.pencolor("#1f1f1f")
    t.pensize(2.5)
    t.fillcolor("#f7d633")
    t.begin_fill()
    t.goto(72, -35)
    t.goto(86, -108)
    t.goto(14, -108)
    t.goto(0, -82)
    t.goto(-14, -108)
    t.goto(-86, -108)
    t.goto(-72, -35)
    t.end_fill()


def draw_legs_and_shoes():
    for offset in (-42, 42):
        # Perna
        my_goto(offset - 14, -108)
        t.pencolor("#1f1f1f")
        t.pensize(2.5)
        t.fillcolor("#f4b896")
        t.begin_fill()
        t.goto(offset + 14, -108)
        t.goto(offset + 14, -148)
        t.goto(offset - 14, -148)
        t.goto(offset - 14, -108)
        t.end_fill()

        # Meia branca
        my_goto(offset - 15, -146)
        t.fillcolor("#ffffff")
        t.begin_fill()
        t.goto(offset + 15, -146)
        t.goto(offset + 15, -168)
        t.goto(offset - 15, -168)
        t.goto(offset - 15, -146)
        t.end_fill()

        # Sapato amarelo
        my_goto(offset - 20, -168)
        t.fillcolor("#f2c929")
        t.begin_fill()
        t.goto(offset + 28, -168)
        t.goto(offset + 34, -186)
        t.goto(offset - 24, -186)
        t.goto(offset - 20, -168)
        t.end_fill()


def draw_shirt_and_arms():
    # Braço esquerdo na cintura (atrás do tronco)
    my_goto(-62, 6)
    t.pencolor("#1f1f1f")
    t.pensize(2.5)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(-114, -14)
    t.goto(-102, -34)
    t.goto(-58, -22)
    t.goto(-62, 6)
    t.end_fill()
    draw_circle(-108, -26, 13, "#f4b896")

    # Braço direito levantado (fora da cabeça)
    my_goto(64, 4)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(126, 52)
    t.goto(112, 70)
    t.goto(56, -18)
    t.goto(64, 4)
    t.end_fill()
    draw_circle(122, 64, 14, "#f4b896")

    # Camisola vermelha
    my_goto(-66, 18)
    t.fillcolor("#d92b2b")
    t.begin_fill()
    t.goto(66, 18)
    t.goto(76, -38)
    t.goto(-76, -38)
    t.goto(-66, 18)
    t.end_fill()


def draw_head():
    # Cabeça oval limpa
    draw_oval(8, 86, 96, 72, "#f4b896", pensize=2.5)

    # Cabelo preto no topo
    draw_oval(8, 128, 92, 34, "#141414", pensize=2.5)
    draw_oval(10, 96, 92, 30, "#f4b896", outline_color="#f4b896", pensize=1)

    # Contorno lateral do rosto por cima para fechar bem
    draw_oval(8, 86, 96, 72, "", outline_color="#1f1f1f", pensize=2.5)

    # Olhos
    draw_circle(-26, 92, 16, "#141414")
    draw_circle(-22, 96, 5, "#ffffff")

    draw_circle(48, 90, 16, "#141414")
    draw_circle(52, 94, 5, "#ffffff")

    # Sobrancelhas grossas características
    t.pensize(9)
    t.pencolor("#141414")
    my_goto(-48, 118)
    t.goto(-16, 124)
    my_goto(28, 122)
    t.goto(62, 116)

    # Boca
    draw_oval(16, 54, 18, 11, "#7c3f4c", pensize=2)


def main():
    screen = t.Screen()
    screen.setup(width=600, height=600)
    screen.title("Shin-chan - Turtle")
    t.tracer(False)

    draw_legs_and_shoes()
    draw_pants()
    draw_shirt_and_arms()
    draw_head()

    t.tracer(True)
    t.hideturtle()
    t.done()


if __name__ == "__main__":
    main()
