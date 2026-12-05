from csv import DictReader
from datetime import datetime
from numpy import array as nparr

xlist = []
ylist = []
base_date = datetime.strptime("2026-11-1", "%Y-%m-%d")
with open('./dataset.csv', newline='') as f:
    reader = DictReader(f)
    for row in reader:
        t = (datetime.strptime(row['date'], "%Y-%m-%d") - base_date).days + 1
        xlist.append(t)
        ylist.append(float(row['value']))

xlist = nparr(xlist)
ylist = nparr(ylist)
