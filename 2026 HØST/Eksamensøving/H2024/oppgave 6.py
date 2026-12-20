from sympy import Matrix, pprint


A = Matrix([
    [1, 2, 3],
    [0, 1, 4],
    [5, 6, 0]
])

pprint(A.inv())