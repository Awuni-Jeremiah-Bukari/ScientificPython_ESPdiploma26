class complex:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        complex.__add__ = self.add

    def add(self, other):
        return complex(self.x + other.x, self.y + other.y)

    
    

