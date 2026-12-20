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
pprint(y_p)

# Find A and B
A, B = symbols("A B")
template = A*cos(2*x) + B*sin(2*x)

coeff = solve_undetermined_coeffs(Eq(y_p, template), [A, B], x)

print("Eksakt:", coeff)
print("Desimal:", {symb: round(val, 2) for symb, val in coeff.items()})

# * => SVAR PÅ OPPGAVE 13 ER: {A: -0.05, B: -0.03}
