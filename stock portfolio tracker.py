#stock portfolio tracker
import csv

# ---------------- STOCK PRICES ----------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

portfolio = []
total_investment = 0

print("\n📈 STOCK PORTFOLIO TRACKER 📈")
print("----------------------------------")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")
print("----------------------------------")

# ---------------- USER INPUT ----------------
while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Invalid stock name. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("❌ Quantity must be greater than zero.")
            continue
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity
    total_investment += investment

    portfolio.append([stock_name, price, quantity, investment])

    print(f"✅ Added {stock_name} | Investment: ₹{investment}")

# ---------------- DISPLAY RESULT ----------------
print("\n📊 PORTFOLIO SUMMARY")
print("----------------------------------")
for item in portfolio:
    print(f"Stock: {item[0]}, Quantity: {item[2]}, Value: ₹{item[3]}")

print("----------------------------------")
print(f"💰 Total Investment Value: ₹{total_investment}")

# ---------------- SAVE TO TXT ----------------
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("----------------------------------\n")
    for item in portfolio:
        file.write(f"{item[0]} | Qty: {item[2]} | Value: ₹{item[3]}\n")
    file.write("----------------------------------\n")
    file.write(f"Total Investment: ₹{total_investment}\n")

# ---------------- SAVE TO CSV ----------------
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock Name", "Price", "Quantity", "Investment"])
    writer.writerows(portfolio)
    writer.writerow(["", "", "Total", total_investment])

print("\n📁 Files Saved Successfully!")
print("✔ portfolio.txt")
print("✔ portfolio.csv")
print("\n🎉 Project Completed!")
