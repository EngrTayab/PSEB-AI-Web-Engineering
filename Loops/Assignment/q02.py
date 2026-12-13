#Q2. Long city names  Print only the cities with more than 6 letters.

cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]

for i in cities:
    if len(i)>6:
        print(i)