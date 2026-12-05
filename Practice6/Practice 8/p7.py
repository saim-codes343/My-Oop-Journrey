class Shape:
    def __init__(self, category, unit):
        self.category = category
        self.unit = unit

    def __str__(self):
        return f"Category: {self.category} Unit: {self.unit}"


class Rectangle(Shape):
    def __init__(self, category, unit, length, width):
        super().__init__(category, unit)
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def __str__(self):
        return (super().__str__()
                + f"\nRectangle: {self.length} x {self.width}"
                + f"\nArea: {self.area()}"
                + f"\nPerimeter: {self.perimeter()}")


class Circle(Shape):
    PI = 3.14

    def __init__(self, category, unit, radius):
        super().__init__(category, unit)
        self.radius = radius

    def area(self):
        return round(Circle.PI * self.radius ** 2, 2)

    def circumference(self):
        return round(2 * Circle.PI * self.radius, 2)

    def __str__(self):
        return (super().__str__()
                + f"\nCircle: radius {self.radius}"
                + f"\nArea: {self.area()}"
                + f"\nCircumference: {self.circumference()}")


print("\n===== Task 3 =====")
print(Rectangle("2D", "cm", 8, 5))
print(Circle("2D", "cm", 7))
