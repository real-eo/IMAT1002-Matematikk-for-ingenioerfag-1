from sympy import *

A = Matrix([
    [1, 2, 0],
    [3, 8, 0],
    [0, 0, 1]
])

print(A.det())