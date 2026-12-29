class Triangle:

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def classify(self) -> str:

        if (self.x + self.y <= self.z or
            self.x + self.z <= self.y or
            self.y + self.z <= self.x):
            return "Invalid"

        if self.x == self.y == self.z:
            return "Equilateral"

        elif self.x == self.y or self.y == self.z or self.x == self.z:
            return "Isosceles"

        else:
            return "Scalene"

t1 = Triangle(5, 5, 5)
t2 = Triangle(5, 5, 8)
t3 = Triangle(4, 5, 6)
t4 = Triangle(1, 2, 5)

print(t1.classify())
print(t2.classify())
print(t3.classify())
print(t4.classify())