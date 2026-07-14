from market import generate_price
from strategy import calculate_average, decide_action
from portfolio import buy, sell


price = 100
trade_number = 0

starting_cash = 1000
cash = 1000
shares = 0

position = False

price_history = []

today = generate_price(price)

price_history.append(today)

average_price = calculate_average(price_history)

print("Average:", average_price)


print("yesterday:", price)
print("today:", today)