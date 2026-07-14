def buy(cash, shares, price):

    if cash >= price:

        cash -= price
        shares += 1

        return cash, shares

    return cash, shares



def sell(cash, shares, price):

    if shares > 0:

        cash += price
        shares -= 1

    return cash, shares