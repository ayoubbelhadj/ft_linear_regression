import csv
import numpy as np
import matplotlib.pyplot as plt


def main():
    mileages = []
    prices = []
    try:
        with open('data.csv', mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # skip the header
            for row in reader:
                if len(row) >= 2:
                    mileages.append(float(row[0]))
                    prices.append(float(row[1]))
    except FileNotFoundError:
        print("Error: 'data.csv' not found.")
        return
    except ValueError:
        print("Error: 'data.csv' contains invalid non-numeric data.")
        return

    mileages = np.array(mileages)
    prices = np.array(prices)
    m = len(prices)
    if m == 0:
        print("Error: Dataset is empty.")
        return

    # Normalize the mileage
    km_min = mileages.min()
    km_max = mileages.max()
    mileages_norm = (mileages - km_min) / (km_max - km_min)

    # Gradient descent
    theta0 = 0.0
    theta1 = 0.0
    learning_rate = 0.1
    epochs = 1000

    for _ in range(epochs):
        estimates = theta0 + theta1 * mileages_norm
        errors = estimates - prices
        tmp_theta0 = learning_rate * (1 / m) * np.sum(errors)
        tmp_theta1 = learning_rate * (1 / m) * np.sum(errors * mileages_norm)
        theta0 -= tmp_theta0
        theta1 -= tmp_theta1

    # Convert the thetas back to raw-mileage units
    theta1_real = theta1 / (km_max - km_min)
    theta0_real = theta0 - theta1 * km_min / (km_max - km_min)

    with open('theta.csv', 'w') as f:
        f.write(f"{theta0_real},{theta1_real}\n")
    print()
    print(f"theta0 = {theta0_real}, theta1 = {theta1_real}")

    # Bonus: plot the data and the regression line
    plt.scatter(mileages, prices, color="blue", label="real data")
    x_line = np.array([km_min, km_max])
    y_line = theta0_real + theta1_real * x_line
    plt.plot(x_line, y_line, color="red", label="regression line")
    plt.xlabel("mileage (km)")
    plt.ylabel("price")
    plt.title("Car price vs mileage")
    plt.legend()
    plt.savefig("Graph.png")


if __name__ == "__main__":
    main()
