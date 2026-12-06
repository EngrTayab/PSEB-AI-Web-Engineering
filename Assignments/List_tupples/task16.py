stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)
rates+=(550,)
rates_copy = list(rates)
rates_copy.sort()

stock.append('oil')
print(stock)

print(rates_copy[-1], rates_copy[0])

stocksort=sorted(stock)

print(stock,stocksort)
