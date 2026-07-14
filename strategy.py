def calculate_average(prices):

    if len(prices) >= 3:
        prices = prices[-3:]

    total = sum(prices)
    average = total / len(prices)

    return average


def decide_action(price, average_price, position):

    if price > average_price and not position:
        return "BUY"

    elif price < average_price and position:
        return "SELL"

    else:
        return "HOLD"