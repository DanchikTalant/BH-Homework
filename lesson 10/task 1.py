from turtle import *
from random import randint, choice
from time import sleep


def catch_any(t_n):
    def catch(x,y):
        ts[t_n].goto(randint(-100, 100),randint(-100, 100))
        ts[t_n].left(randint(0, 360))
        global click_count, num_of_t, timer
        click_count += 1
        print(click_count)
        if click_count % timer == 0:
            num_of_t += 1
            add_turtle()
        
    return catch

def add_turtle():
    global num_of_t, ts, colors
    t = Turtle('turtle')
    t.speed(0)
    t.color(choice(colors))
    t.left((randint(1, 12) * 30))
    x = catch_any(len(ts))
    t.onclick(x)
    ts.append(t)

num_of_t = 3 or int(input("Введите сколько будет черепах? "))
timer = 1 or int(input("Сколько кликов до появления новой черепахи? "))
colors = ["red", "blue", "green", "purple", "brown"]

ts = []
click_count = 0

scr = Screen()
scr.setup(800, 800)
scr.tracer(1)

for i in range(num_of_t):
    add_turtle()

finish = False

while not finish:
    for t in ts: # берем каждую черепаху из списка
        t.forward(3+click_count) # вперед на 3 пикселя
        
        # проверяем позицию всех черепах не вышли ли они за границы
        if max([abs(xy) for xy in [t.xcor(), t.ycor()] for t in ts]) > 400:
            finish = True
    

mainloop()