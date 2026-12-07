def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    nb_col = range(len(a[0]))
    # print(len(a[0]))
    col = {k:[] for k in nb_col}
    for k in nb_col:
        for v in a:
            col[k].append(v[k])
    # print(col)
    return [col[x] for x in col]