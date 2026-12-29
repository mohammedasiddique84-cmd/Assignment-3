import math

class Circle:
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def get_area(self) -> float:
        return math.pi * self.radius ** 2

    def get_perimeter(self) -> float:
        return 2 * math.pi * self.radius
    
circle = Circle(5)
print(circle.get_area())       
print(circle.get_perimeter())