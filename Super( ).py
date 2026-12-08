# super () = Function used in a child class to call methods from a parent class (superclass).
#            Allows you to extend the functionality of the inherited methods

class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"it is {self.color} and {'filled' if self.is_filled else 'not filled'}")


class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

class Square(Shape):
    def __init__(self, color, is_filled, length):
        super().__init__(color, is_filled)
        self.length = length

    def describe(self):
        super().describe()
        print(f"The area of the square is {self.length}")

class Triangle(Shape):
    def __init__(self, color, is_filled, base, height):
        super().__init__(color, is_filled)
        self.base = base
        self.height = height    

triangle = Triangle("Red", True, 10, 5)
square = Square("Blue", False, 8)

square.describe()
