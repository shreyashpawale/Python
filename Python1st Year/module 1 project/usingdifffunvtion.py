
import math

def rectangle(l=2, b=3):
    return l * b

def square(s=5):
    return s * s

def triangle(b=8, h=3):
    return 0.5 * b * h

def circle(r=4):
    return math.pi * r * r


print("Area of rectangle:", rectangle(l=6, b=4))
print("Area of square:", square(s=6))
print("Area of triangle:", triangle(b=10, h=5))
print("Area of circle:", round(circle(r=3), 2))
