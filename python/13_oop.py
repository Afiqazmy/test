# Object Oriented Programming (OOP)

# Inheritance:
# Relationship between classes
# Child classes can override or extend parent functionality

# Example:
# Inheritance
class Shape:    # Parent class
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0
    
class Circle(Shape):    # Child inherits from Shape
    def __init__(self, radius):
        super().__init__("Cirlce")
        self.radius = radius

    def area(self):     # Override parent method
        return 3.14 * self.radius * self.radius
    
class Square(Shape):    # Child inherits from Shape
    def __init__(self, side):
        super().__init__("Square")
        self.side = side

    def area(self):     # Override parent method
        return self.side * self.side
    
# Both Circle and Square inherit 'name' attribute from Shape
circle = Circle(5)
square = Square(4)

print(circle.name)      # "Circle" (inherited from Shape)
print(square.name)      # "Square" (inherited from Shape)


# Polymorphism:
# Using the same interface for different types
# Same method can behae differently for different objects

# Example:
# Polymorphism:
def print_area(shape):      # Takes any Shape
    print(f"{shape.name} area: {shape.area()}")

# Same method call, different behaviours
print_area(circle)      # "Circle area: 78.5"
print_area(square)      # "Square area: 16"

# Or with a list
shapes = [Circle(3), Square(5), Circle(2)]
for shape in shapes:
    print_area(shape)       # Same code, different results