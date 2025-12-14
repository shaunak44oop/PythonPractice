import math


class Shape:
    def __init__(self, name_of_shape):
        self.name_of_shape=name_of_shape
    def area(self):
        return "Calculating area"

class Rectangle(Shape):
    def __init__(self, name_of_shape, length, breadth):
        super().__init__(name_of_shape)
        self.length=length
        self.breadth=breadth
    def area(self):
        return f"The area is {self.length*self.breadth} square units"

    def test(self, param1, param2, param3=10): #default parameter
        print (f"{param1}, {param2}, {param3}")

class Circle(Shape):
    def __init__(self, name_of_shape, radius):
        super().__init__(name_of_shape)
        self.radius=radius
    def area(self):
        return f"The area is {math.pi*(self.radius**2)} square units"

if __name__=="__main__":
    shape1=Shape("Generic")
    print(shape1.area())

    rectangle1=Rectangle("Rectangle 1", 5, 12)
    print(rectangle1.area())

    circle1=Circle("Circle 1", 5)
    print(circle1.area())

    rectangle1.test(1,2)