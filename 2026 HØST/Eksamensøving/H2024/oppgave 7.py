from sympy import *


z = sympify("4 - 2*I")
pprint(z)

# A)
print("a)")
pprint(re(z))
pprint(im(z))

# B)
print("\nb)")
r = Abs(z);                         print("r:", round(r, 2))
theta = arg(z);                     print("theta:", round(theta, 2))

c = cos(theta, evaluate=False);     print("c:", round(c, 2))
s = sin(theta, evaluate=False);     print("s:", round(s, 2))

Is = Mul(I, s, evaluate=False)

print("Trigonometry form:")
pprint(Mul(r, Add(c, Is)))

# C)
print("\nc)")

print("Exponent form:")
pprint(Mul(r, exp(I * theta), evaluate=False))
