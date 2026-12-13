"""Functions for calculating steps in exchanging currency.

Python numbers documentation: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex

Overview of exchanging currency when travelling: https://www.compareremit.com/money-transfer-tips/guide-to-exchanging-currency-for-overseas-travel/
"""



def exchange_money(budget, exchange_rate):
    """ calculate exchanged money (by exchanged rate) """
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """ Calculate budget remaing after exchanging a given amount from the budget """
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """ Get value of n bills given their denomination (individual value) """
    return int(denomination * number_of_bills)


def get_number_of_bills(amount, denomination):
    """ Get the number of bills given an amount and the denomination"""
    return amount // denomination


def get_leftover_of_bills(amount, denomination):
    """ Get the leftover (can't fraction the bills) """
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """ Convert budget considering the spread (interests on change) """
    spread_rate = exchange_rate * (spread / 100)
    exchange_rate_with_spread = exchange_rate + spread_rate
    exchange = exchange_money(budget, exchange_rate_with_spread)
    number_of_bills = get_number_of_bills(exchange, denomination)
    return get_value_of_bills(denomination, number_of_bills)
