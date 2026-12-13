#Q8. Unique values and the most frequent  Page 2 of 4Python Assignment: Loops, Conditions & Collections Use a dictionary to count how many times each number appears. Then print the unique numbers and the one that appears most.


numbers = [3, 5, 3, 8, 5, 3, 9]

# 1. Count occurrences using a dictionary
counts = {}
for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

# 2. Extract unique numbers (the keys of the dictionary)
unique_numbers = list(counts.keys())

# 3. Find the most frequent number using a loop and condition
most_frequent = None
highest_count = 0

for num, count in counts.items():
    if count > highest_count:
        highest_count = count
        most_frequent = num

# Print the results
print("Counts:", counts)
print("Unique numbers:", unique_numbers)
print(f"Most frequent number: {most_frequent} (appears {highest_count} times)")


