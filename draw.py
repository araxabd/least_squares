import csv
import numpy as np
import matplotlib.pyplot as plt
# .
from solve import linear_ls, degree2_ls, degree3_ls

xlist = []
ylist = []
with open("./dataset.csv", newline='') as f:
    reader = csv.DictReader(f)
    for i in reader:
        xlist.append(i['date'])
        ylist.append(i['value'])

xlist = [int(i[-2:]) for i in xlist]
ylist = [float(i) for i in ylist]


xlist = np.array(xlist)
ylist = np.array(ylist)


plt.scatter(xlist, ylist, label="Original data")
x_fit = np.linspace(min(xlist), max(xlist), 200)


a0, a1 = linear_ls(xlist, ylist)
y_fit = a0 + a1 * x_fit
plt.plot(x_fit, y_fit, color="red", label="degree 1")

a0, a1, a2 = degree2_ls(xlist, ylist)
y_fit = a0 + a1 * x_fit + a2 * (x_fit**2)
plt.plot(x_fit, y_fit, color="blue", label="degree 2")

a0, a1, a2, a3 = degree3_ls(xlist, ylist)
y_fit = a0 + a1*x_fit + a2*(x_fit**2) + a3*(x_fit**3)

#mu = (max(xlist) + min(xlist)) / 2
#s = (max(xlist) - min(xlist)) / 2
#
#zlist = (xlist - mu) / s
#z_fit = (x_fit - mu) / s
#
#a0, a1, a2, a3 = degree3_ls(zlist, ylist)
#
#y_fit = a0 + a1*z_fit + a2*z_fit**2 + a3*z_fit**3
#
plt.plot(x_fit, y_fit, color="black", label="degree 3")

print(a0 + a1*34 + a2*(34**2) + a3*(34**3))


plt.xlabel("Time")
plt.ylabel("USD price (Toman)")
plt.legend()
plt.grid()
plt.show()
