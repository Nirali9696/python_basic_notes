import turtle
import math
import colorsys
import time
import random

screen = turtle.Screen()
screen.setup(width=1100,height=850)
screen.bgcolor("#02010a")
screen.title("SAMURAI EFFECT")
screen.tracer(4)
drawer = turtle.Turtle()
drawer.hideturtle()
drawer.speed(0)
tip = turtle.Turtle()
tip.shape("circle")
tip.shapesize(0.5,0.5)
tip.color("#ffffff")
tip.penup()
hud = turtle.Turtle()
hud.hideturtle()
hud.penup()

hue_offset = 0.0
draw_delay = 0.005
is_paused = False
draw_speed_multiplier = 1
total_lines_drawn = 0
should_reset = False