nums = [10, 20, 30, 40, 50]
first, *middle, last = nums
swapped = [last] + middle + [first]
print(swapped)