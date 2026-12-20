from sympy import sympify


# Example:
#   r1 = [1, 2, -1, 2]
#   r2 = [2, 4, 1, 5]
#   r3 = [-1, -2, 2, -1]

def rowOp(target, source, scalar):
    if target is source:    target[:] = [sympify(tar) / sympify(scalar) for tar in target]
    else:                   target[:] = [sympify(tar) + sympify(scalar)*sympify(src) for tar, src in zip(target, source)]
    return target
