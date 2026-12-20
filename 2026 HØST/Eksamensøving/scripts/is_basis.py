from sympy import Matrix


def is_basis(vectors, dimension):
    # 1. Check if the number of vectors matches the dimension
    if len(vectors) != dimension:
        return False
    
    # 2. Construct a matrix with the vectors as columns
    M: Matrix = Matrix.hstack(*vectors)
    
    # 3. Verify the matrix shape (n x n) and check if rank == n
    if M.rows != dimension:
        return False
        
    return M.rank() == dimension
