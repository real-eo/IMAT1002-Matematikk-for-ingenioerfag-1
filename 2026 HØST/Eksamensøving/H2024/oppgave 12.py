from sympy import * 


x = symbols('x')
y = Function('y')

ode = Eq(y(x) * diff(y(x), x), exp(3*x))

ics = {(y(x)).subs(x, 0): 1}

sol = dsolve(ode, y(x), ics=ics)
pprint(sol)

# Find correct alternative:
testAlternative = sqrt(Rational(2, 3)*exp(3*x) + Rational(1, 3))            # Alternative 2

print(sol.rhs.equals(testAlternative))

# * => SVAR PÅ OPPGAVE 12 ER: Svar alternativ nr. 2 

