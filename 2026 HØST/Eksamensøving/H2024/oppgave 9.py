from sympy import *


expr = Eq(sympify("z**3"), I*8)

pprint(solve(expr))


# Rotere 120 grader fra r1
r1 = sympify("-2*I")

radius = Abs(r1);   print("radius:", radius)
theta = arg(r1);    
offset = rad(Rational(360, 3))

print(r"r2_{theta}:", theta+offset, "  (theta + offset)")
print(r"r3_{theta}:", theta-offset, "  (theta - offset)")
print()

c2 = cos(theta+offset, evaluate=False);     print("c2:", c2)
c3 = cos(theta-offset, evaluate=False);     print("c3:", c3)

s2 = sin(theta+offset, evaluate=False);     print("s2:", s2)
s3 = sin(theta-offset, evaluate=False);     print("s3:", s3)

Is2 = Mul(s2, I, evaluate=False)
Is3 = Mul(s3, I, evaluate=False)

print("\nr2 expression:"); pprint(Mul(radius, Add(c2, Is2)))
print("\nr3 expression:"); pprint(Mul(radius, Add(c3, Is3)))
