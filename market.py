import random


def generate_price(previous_price):
    change = random.randint(-5, 5)

    new_price = previous_price + change

    return new_price