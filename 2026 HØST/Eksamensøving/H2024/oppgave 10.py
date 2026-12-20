from sympy import *


area = integrate(sympify("x**2 * exp(x**3/3)"), (Symbol("x"), 0, 3))
# area = Integral(sympify("x**2 * exp(x**3/3)")).doit()

print(area)
# print(area.subs({"x": 3}) - area.subs({"x": 0}))

print(round(area, 0))

# * => SVAR PÅ OPPGAVE 10 ER: -1 + exp(9) ~= 8102.