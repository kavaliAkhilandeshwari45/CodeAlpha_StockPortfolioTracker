stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 320,
    "AMZN": 3500
}

portfolio = {}
total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' to finish entering stocks.\n")

while True:
    stock_name = input("Enter stock name: ").upper()
    
    if stock_name == "DONE":
        break
    
    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity
    else:
        print("❌ Stock not available in our list.\n")

print("\n📊 Portfolio Summary")
print("---------------------")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(f"{stock} - {quantity} shares × ${price} = ${investment}")

print("\n💰 Total Investment Value: $", total_investment)

save_option = input("\nDo you want to save the result to a file? (yes/no): ").lower()

if save_option == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            file.write(f"{stock} - {quantity} shares × ${price} = ${investment}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}")
    
    print("✅ Portfolio saved successfully to portfolio_summary.txt")
