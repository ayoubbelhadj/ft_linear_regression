import csv
import numpy as np


mileages = []
prices = []
with open('data.csv') as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        mileages.append(float(row[0]))
        prices.append(float(row[1]))

mileages = np.array(mileages)
prices = np.array(prices)

theta0 = 0.0
theta1 = 0.0
try:
    with open('theta.csv') as f:
        line = f.readline()
        parts = line.strip().split(',')
        theta0 = float(parts[0])
        theta1 = float(parts[1])
except FileNotFoundError:
    exit(1)

m = len(prices)
predicted = theta0 + theta1 * mileages

ss_res = np.sum((prices - predicted) ** 2)
ss_tot = np.sum((prices - prices.mean()) ** 2)

r2 = 1 - (ss_res / ss_tot)
print(f"R^2 (precision): {r2}")
print(f"About {r2 * 100:.2f}% of the variation in price is explained.")
