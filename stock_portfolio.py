# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 400,
    "AMZN": 200
}

# Store portfolio information
portfolio = {}

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

# Display available stocks
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Get user investment details
while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    # Add quantity if stock already exists
    if stock_name in portfolio:
        portfolio[stock_name] += quantity
    else:
        portfolio[stock_name] = quantity

    print("Stock added successfully!")

# Calculate total investment
total_investment = 0

print("\n================================")
print("       PORTFOLIO SUMMARY")
print("================================")

if not portfolio:
    print("No stocks added to portfolio.")

else:
    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(f"\nStock: {stock}")
        print(f"Price per share: ${price}")
        print(f"Quantity: {quantity}")
        print(f"Investment: ${investment}")

    print("\n--------------------------------")
    print(f"Total Investment: ${total_investment}")
    print("--------------------------------")

    # Save portfolio details to a text file
    with open("portfolio.txt", "w") as file:

        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=======================\n")

        for stock, quantity in portfolio.items():

            price = stock_prices[stock]
            investment = price * quantity

            file.write(f"\nStock: {stock}\n")
            file.write(f"Price: ${price}\n")
            file.write(f"Quantity: {quantity}\n")
            file.write(f"Investment: ${investment}\n")

        file.write(f"\nTotal Investment: ${total_investment}")

    print("\nPortfolio saved successfully to portfolio.txt")

print("\nThank you for using Stock Portfolio Tracker!")