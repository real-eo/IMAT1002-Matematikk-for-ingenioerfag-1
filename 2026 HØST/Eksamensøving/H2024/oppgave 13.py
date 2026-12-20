from sympy import * 


x = symbols('x')
y = Function('y')

ode = Eq(4 * diff(y(x), x, 2) - 4 * diff(y(x), x) + y(x), cos(2*x))

print("Hel løsning (y_h(x) + y_p(x)):")
sol = dsolve(ode, y(x))
pprint(sol)

# Separate particular solution from homogenus
constants = sol.free_symbols - {x}

print("Partikulær løsning (y_p(x)): ")
y_p = sol.rhs.subs({c: 0 for c in constants})
pprint(y_p)                                     # PRINTS: -8*sin(2*x)/289 - 15*cos(2*x)/289

# =>:   A*cos(2*x) + B*sin(2*x) = -8*sin(2*x)/289 - 15*cos(2*x)/289
#       B*sin(2*x) + A*cos(2*x) = -8*sin(2*x)/289 - 15*cos(2*x)/289
#      {B*sin(2*x) = -8*sin(2*x)/289, A*cos(2*x) = -15*cos(2*x)/289} => {B = -8/289, A = -15/289}

A, B = symbols("A B")
eqB = Eq(B*sin(2*x), -8*sin(2*x)/289)
eqA = Eq(A*cos(2*x), -15*cos(2*x)/289)

solA = solve(eqA, A)
solB = solve(eqB, B)

print("\nA =", solA)                # Single element
print("B =", solB)                  # Single element

print("\nA ~=", round(solA[0], 2))
print("B ~=", round(solB[0], 2))

# * => SVAR PÅ OPPGAVE 13 ER: {A: -0.05, B: -0.03}

