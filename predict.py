def main():
    theta0 = 0.0
    theta1 = 0.0
    try:
        with open('theta.csv', 'r') as f:
            line = f.readline()
            parts = line.strip().split(',')
            theta0 = float(parts[0])
            theta1 = float(parts[1])
    except FileNotFoundError:
        pass

    mileage = float(input("Enter mileage: "))
    price = theta0 + (theta1 * mileage)
    print(f"Estimated price: {price}")


if __name__ == "__main__":
    main()