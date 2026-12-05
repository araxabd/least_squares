import csv
import numpy as np
from solve import linear_ls, degree2_ls, degree3_ls
from data import xlist, ylist

d = input("degree [1,2,3]: ")
t = input("time [distance with the last day of 2026 October by days]: ")
try:
    d = int(d)
    t = int(t)
    if d == 1:
        a0, a1 = linear_ls(xlist, ylist)
        print(a0 + a1*t)
    elif d == 2:
        a0, a1, a2 = degree2_ls(xlist, ylist)
        print(a0 + a1*t + a2*(t**2))
    elif d == 3:
        a0, a1, a2, a3 = degree3_ls(xlist, ylist)
        print(a0 + a1*t + a2*(t**2) + a3*(t**3))
    else:
        print("The degree is not implemented")
except ValueError:
    print("Wrong Arguments!!")

