# import colorgram
# colors=colorgram.extract('image.jpg',20)
# c=[]
# for i in colors:
#     r=i.rgb.r
#     b=i.rgb.b
#     g=i.rgb.g
#     new_color=(r,g,b)
#     c.append(new_color)
# print(c)
from turtle import Screen

colours=[(249, 228, 17), (213, 13, 9), (198, 12, 35), (231, 228, 5), (197, 69, 20), (33, 90, 188), (43, 212, 71), (234, 148, 40), (33, 30, 152), (16, 22, 55), (66, 9, 49), (244, 39, 149), (65, 202, 229), (14, 205, 222), (63, 21, 10), (224, 19, 111)]
import turtle
import random
tim=turtle.Turtle()
turtle.colormode(255)
#20 size circle
#50 paces diff
#10x10
tim.speed("fastest")
y=-200
for i in range(10):
    x=-100
    tim.penup()
    tim.goto(x,y)
    tim.pendown()
    for _ in range(10):
        tim.color(random.choice(colours))
        tim.dot(20)
        tim.penup()
        tim.forward(50)
        tim.pendown()
    y+=50


















screen=Screen()
screen.exitonclick()