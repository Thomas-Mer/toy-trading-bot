def buy(cash, shares, price):

    if cash >= price:

        cash -= price
        shares += 1

        print(f"Bought 1 share at £{price}")

    else:

        print("Not enough cash.")

    return cash, shares



def sell(cash, shares, price):

    if shares > 0:

        cash += price
        shares -= 1

        print(f"Sold 1 share at £{price}")

    else:

        print("No shares to sell.")

    return cash, shares