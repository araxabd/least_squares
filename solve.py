import numpy as np


def linear_ls(xlist, ylist):
    n = len(xlist)
    sumx = np.sum(xlist)
    sum2x = np.sum(xlist**2)
    A = np.array([
        [n, sumx],
        [sumx, sum2x]
        ], dtype=float)
    b = np.array([np.sum(ylist), np.sum(xlist * ylist)], dtype=float)

    if np.linalg.matrix_rank(A) < 2:
        raise ValueError("not solvable")

    a0, a1 = np.linalg.solve(A, b)
    return a0, a1


def degree2_ls(xlist, ylist):
    n = len(xlist)
    sumx = np.sum(xlist)
    sum2x = np.sum(xlist ** 2)
    sum3x = np.sum(xlist ** 3)
    sum4x = np.sum(xlist ** 4)
    sumy = np.sum(ylist)
    sumxy = np.sum(xlist * ylist)
    sumx2y = np.sum((xlist **2)*ylist)
    A = np.array([
        [n, sumx, sum2x],
        [sumx, sum2x, sum3x],
        [sum2x, sum3x, sum4x]
        ], dtype=float)
    b = np.array([sumy, sumxy, sumx2y])

    if np.linalg.matrix_rank(A) < 3:
        raise ValueError("not solvable")

    a0, a1, a2 = np.linalg.solve(A,b)
    return a0, a1, a2

def degree3_ls(xlist, ylist):
    pass
