from sympy import * 


c, s, t = symbols("c s t")

v1 = Matrix([1, 8, 0])
v2 = Matrix([2, c, 5])
v3 = Matrix([1, 3, -25])

expr = Eq(v3, s*v1 + t*v2)

sol = solve(expr, (c, s, t))

print(sol)
