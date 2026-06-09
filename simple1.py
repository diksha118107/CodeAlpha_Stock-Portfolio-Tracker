# Stock Portfolio Tracker

# Dictionary with stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 160
}

# Variable to store total investment
total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:

    # Get stock name
    stock_name = input("\nEnter stock name (AAPL, TSLA, GOOGLE, AMZN): ").upper()

    # Check if stock exists
    if stock_name in stock_prices:

        # Get quantity
        quantity = int(input("Enter quantity: "))

        # Calculate investment value
        investment = stock_prices[stock_name] * quantity

        # Add to total
        total_investment += investment

        print(f"✅ {stock_name} Investment Value = ${investment}")

    else:
        print("❌ Stock not found!")

    # Ask user to continue
    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

# Display total investment
print("\n📊 Total Investment Value = $", total_investment)

# Save result to file
save = input("Save result to file? (yes/no): ").lower()

if save == "yes":

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write(f"Total Investment Value = ${total_investment}")

    print("✅ Result saved in portfolio.txt")

print("🎉 Program Completed!")