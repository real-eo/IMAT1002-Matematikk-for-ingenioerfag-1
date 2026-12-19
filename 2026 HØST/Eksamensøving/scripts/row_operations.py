r1 = [1, 2, -1, 2]
r2 = [2, 4, 1, 5]
r3 = [-1, -2, 2, -1]

def rowOp(target, source, scalar):
    target[:] = [tar + scalar*src for tar, src in zip(target, source)]
    return target