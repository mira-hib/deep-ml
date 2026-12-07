def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:


    if len(a[0]) != len(b):
        return -1
    b = [list(col) for col in zip(*b)]
    final = []
    res = []
    for j in a:
        for i in b:
            res.append(sum([e*f for e,f in zip(i,j)]))
        final.append(res)
        res = []
    return final
