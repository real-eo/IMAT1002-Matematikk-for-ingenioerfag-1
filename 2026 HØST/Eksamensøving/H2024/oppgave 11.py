from sympy import *


# f(t) = t**3 * exp(t)
f = sympify("t**3 * exp(t)")

altsA = [
    sympify("3*t**3 * exp(t) + t**2 * exp(t)"),     # False
    sympify("(3*t**2 + t**3)*exp(t)"),              # True      <-- CORRECT
    sympify("2*t**2 * exp(t) + t**3 * exp(t)"),     # False
    sympify("2*t**2 * exp(t)"),                     # False
    sympify("3*t**2 * exp(t)"),                     # False
    sympify("t**3 * exp(t)")                        # False
]

# A
print("a)")
sol = simplify(f.diff())

for alt in altsA:
    print(sol.equals(alt))
    
# * =>  SVAR PÅ OPPGAVE 11a ER: Svar alternativ nr. 2 
df = [alt for alt in altsA if sol.equals(alt)][0]


# B
print("\nb)")
altsB = [
    sympify("t") * df - sympify("2") * f,               # False
    sympify("t") * df - sympify("exp(t)") * f,          # False
    sympify("t") * df - sympify("exp(t)") * f,          # False
    df - sympify("3/t") * f - f,                        # True      <-- CORRECT
    df - sympify("(t**2 - exp(t))") * f,                # False
    df - sympify("3/t") * f                             # False
]

for alt in altsB:
    print(alt.equals(0))

# * =>  SVAR PÅ OPPGAVE 11b ER: Svar alternativ nr. 4
    