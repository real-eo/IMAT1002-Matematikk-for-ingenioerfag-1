from sympy import sympify, simplify


# Example:
#   r1 = [1, 2, -1, 2]
#   r2 = [2, 4, 1, 5]
#   r3 = [-1, -2, 2, -1]

def rowOp(target, source, scalar, self_operator='*'):
    if target is source:    
        target[:] = [
                 simplify((sympify(tar) / sympify(scalar))) if self_operator == "/"     # Self-divide if operator specified 
            else simplify(sympify(tar) * sympify(scalar))                               # as "/", else self-multipy (scale) 
        for tar in target]
    else:                   
        target[:] = [
            simplify(sympify(tar) + sympify(scalar)*sympify(src)) 
        for tar, src in zip(target, source)]
    return target
