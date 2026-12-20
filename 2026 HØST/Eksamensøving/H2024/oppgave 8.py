from sympy import *


z1 = sympify("2 + I")
z2 = sympify("5 + 5*I")

# A
print("a)")
pprint(simplify(z1 * z2))


# B
print("\nb)")
pprint(simplify(z1.conjugate()*z2))


# C
print("\nc)")
pprint(simplify(z1/z2))