# Task 13: Update a price tuple
prices = (250, 400, 150)

# prices[0] = 300
# TypeError: 'tuple' object does not support item assignment

prices_list = list(prices)
prices_list[0] = 300
prices = tuple(prices_list)
print(prices)

prices += (500,)
print(prices)

prices_list = list(prices)
prices_list.remove(400)
prices = tuple(prices_list)
print(prices)