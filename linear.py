import numpy as np


def linear_least_squares(xlist, ylist):
    n = len(xlist)
    A = np.array([
        [n, np.sum(xlist)],
        [np.sum(xlist), np.sum(xlist**2)]
        ], dtype=float)
    b = np.array([np.sum(ylist), np.sum(xlist * ylist)], dtype=float)

    if np.linalg.matrix_rank(A) < 2:
        raise ValueError("not solvable")

    a0, a1 = np.linalg.solve(A, b)
    return a0, a1

