# Shape Drawing Application using Abstraction

from abc import ABC, abstractmethod
import math


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def draw(self):
        print("Drawing a Circle with radius", self.radius)



class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def draw(self):
        print("Drawing a Rectangle with length", self.length, "and width", self.width)



class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    def draw(self):
        print("Drawing a Triangle with base", self.base, "and height", self.height)




print("===== Shape Drawing Application =====")

circle = Circle(5)
rectangle = Rectangle(10, 4)
triangle = Triangle(6, 8)

shapes = [circle, rectangle, triangle]

for shape in shapes:
    shape.draw()
    print("Area:", shape.area())
    print()