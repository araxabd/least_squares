import csv
import numpy as np
from datetime import datetime
from solve import linear_ls, degree2_ls, degree3_ls
from data import xlist, ylist

d = input("degree [1,2,3]: ")
t = input("time [Y-m-d]: ")
base_date = datetime.strptime("2026-11-1", "%Y-%m-%d")
try:
    d = int(d)
    t = (datetime.strptime(t, "%Y-%m-%d") - base_date).days + 1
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

