from sympy import *


A = Matrix([
    [3, 1],
    [1, 1]
])


# B
print("b)")
print("Egenverdier:")   
pprint(A.eigenvals())                       # PRINT FORMAT: {egenverdi: multiplisitet}

print("\nEgenvektorer:")
pprint(A.eigenvects())                      # PRINT FORMAT: (egenverdi, multiplisitet, [egenvektor])


# C
print("\nc)")
t = symbols("t")
x1, x2 = symbols("x1 x2", cls=Function)

ode1 = Eq(diff(x1(t), t), 3*x1(t) + x2(t))
ode2 = Eq(diff(x2(t), t),   x1(t) + x2(t))

sol_system = dsolve((ode1, ode2))

pprint(sol_system)


# D
print("\nd)")

ics = {x1(t).subs(t, 0): 2, x2(t).subs(t, 0): sqrt(2)}
sol_ivp = dsolve((ode1, ode2), ics=ics)
pprint(sol_ivp)

