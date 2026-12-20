from sympy import Matrix


A = Matrix([
    [1, 1, 0],
    [0, 0, 2],
    [1, 1, 2]
])

B = Matrix([
    [1, 1, 0],
    [0, 1, 0],
    [1, 0, 0]
])

C = Matrix([
    [1, 0, 0],
    [1, 1, 0],
    [1, 1, 1]
])


print("Rank A: ", A.rank())
print("Rank B: ", B.rank())
print("Rank C: ", C.rank())


# * => SVAR PÅ OPPGAVE 5 ER: Svar alternativ nr. 5
