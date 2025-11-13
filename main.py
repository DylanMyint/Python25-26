from myFunctions import *
from random import randint
#bob.speed(0)
turtle.tracer(0)
turtle.colormode(255)
turtle.bgcolor("black")

home()
bob.setheading(67)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    oppositecomet(c, 230, 23)
    bob.right(92)

bob.setheading(80)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    comet(c, 200, 23)
    bob.left(92)

bob.setheading(70)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    oppositecomet(c, 170, 23)
    bob.right(92)

bob.setheading(23)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    comet(c, 140, 23)
    jump(0, 0)
    bob.left(92)

bob.setheading(41)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    oppositecomet(c, 110, 23)
    bob.right(92)

bob.setheading(61)
for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    comet(c, 80, 23)
    bob.left(92)

for times in range(200):
    c = (times + 1, 0, 255 - times)
    jump(0, 0)
    oppositecomet(c, 50, 23)
    bob.right(92)
