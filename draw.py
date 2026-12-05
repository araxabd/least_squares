import csv
import numpy as np
import matplotlib.pyplot as plt
# .
from solve import linear_ls, degree2_ls, degree3_ls
from data import xlist, ylist

plt.scatter(xlist, ylist, label="Original data")
x_fit = np.linspace(min(xlist), max(xlist), 200)


a0, a1 = linear_ls(xlist, ylist)
y_fit = a0 + a1 * x_fit
plt.plot(x_fit, y_fit, color="red", label="degree 1")

a0, a1, a2 = degree2_ls(xlist, ylist)
y_fit = a0 + a1 * x_fit + a2 * (x_fit**2)
plt.plot(x_fit, y_fit, color="purple", label="degree 2")

a0, a1, a2, a3 = degree3_ls(xlist, ylist)
y_fit = a0 + a1*x_fit + a2*(x_fit**2) + a3*(x_fit**3)
plt.plot(x_fit, y_fit, color="black", label="degree 3")



plt.xlabel("Time")
plt.ylabel("USD price (Toman)")
plt.legend()
plt.grid()
plt.show()
