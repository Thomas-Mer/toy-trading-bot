from market import generate_price
from strategy import calculate_average, decide_action
from portfolio import buy, sell


# Starting values

price = 100
trade_number = 0

starting_cash = 1000
cash = 1000
shares = 0

position = False

price_history = []


# Main trading loop

while True:

    trade_number += 1

    # Generate new market price
    today = generate_price(price)

    # Store price history
    price_history.append(today)

    # Calculate moving average
    average_price = calculate_average(price_history)


    print("\n----------------------")
    print("Trade number:", trade_number)
    print("Share price:", today)
    print("Average price:", average_price)


    # Ask strategy what to do
    action = decide_action(today, average_price, position)

    print("Decision:", action)


    # Execute trade

    if action == "BUY":

        cash, shares = buy(cash, shares, today)
        position = True


    elif action == "SELL":

        cash, shares = sell(cash, shares, today)
        position = False


    else:

        print("Holding position...")


    # Portfolio report after every trade

    print("----------------------")
    print("Cash:", cash)
    print("Shares:", shares)
    print("Position:", position)
    print("----------------------")


    # Update price for next loop

    price = today


    # Stop after 10 trades

    if trade_number == 10:
        break



# Final report

profit = cash - starting_cash

print("\n===== FINAL REPORT =====")
print("Final cash:", cash)
print("Final shares:", shares)
print("Profit/Loss:", profit)
print("Price history:", price_history)