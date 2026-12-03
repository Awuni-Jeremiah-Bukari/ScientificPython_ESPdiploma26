import numpy as np

class matrix:
    def wrapper(*args, **kwargs):
        return matrix(*args, **kwargs)
    def __init__(self, data):
        self.data = np.array(data)

    def __add__(self, other):
        return matrix(self.data + other.data)

    def __sub__(self, other):
        return matrix(self.data - other.data)

    def __mul__(self, other):
        return matrix(np.dot(self.data, other.data))

    def __str__(self):
        return str(self.data)


matrix1=matrix() 
matrix2=matrix([]])
print(matrix1.inverse())
#print(matrix1.determinant())
#print(matrix1.eigenvalues())
#print(matrix1+matrix2)
#print(matrix1*matrix2)