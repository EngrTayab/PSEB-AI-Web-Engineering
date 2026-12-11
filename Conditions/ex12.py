#Exercise 12: Ride fare calculator Eligible Not eligible Fare = Rs 100 base + Rs 40 per km. At night (hour 22 or later, or before 6), add 20%. Take the km and the hour (0–23) and print the final fare.

km=int(input('Enter distance in kilometers:'))
hour=int(input('Enter hours 0-23:'))
fare_base=100
fare=fare_base +(40*km)

if hour>=22 or hour<7:
    percentage = fare_base * 0.20
    fare += percentage + fare_base
print(f'{km} km at hour {hour} Total fare {fare}')


    