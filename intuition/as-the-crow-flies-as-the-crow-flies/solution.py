from math import sqrt
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    c =[(i-v)**2 for i,v in zip(a,b)]
    return sqrt(sum(c))
    pass
