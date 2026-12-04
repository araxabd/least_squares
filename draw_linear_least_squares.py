import csv
import numpy as np
import matplotlib.pyplot as plt
# .
from linear import linear_least_squares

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
a0, a1 = linear_least_squares(xlist, ylist)
y_fit = a0 + a1 * x_fit

plt.plot(x_fit, y_fit, color="red", label="Least Squares")

plt.xlabel("Time")
plt.ylabel("USD price")
plt.legend()
plt.grid()
plt.show()
