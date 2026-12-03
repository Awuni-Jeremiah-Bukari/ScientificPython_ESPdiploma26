from numbers import Complex


class complex:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return complex(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Complex(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Complex(self.x*other.x - self.y*other.y,
                       self.x*other.y + self.y*other.x)
    def __str__(self):
        if self.y < 0:
            return f"{self.x} - {abs(self.y)}i"
        return f"{self.x} + {self.y}i"

    
    







