#Q3. Highest and lowest price  Find the highest and lowest price with a loop. Don’t use max() or min().

prices = [450, 1200, 300, 980, 75]
highest=prices[0]
lowest=prices[0]

for i in prices:
    if i>highest:
        highest = i
    else:
        lowest = i
print(highest,'highest')
print(lowest,'lowest')