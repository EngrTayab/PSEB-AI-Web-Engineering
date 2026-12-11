#Exercise 5: Weather advice Take the temperature in °C and print the advice. Temperature (°C) Print Below 10 10 to 25 26 to 35 Cold, wear a jacket Pleasant Warm Above 35 Very hot, stay hydrated

weather_temp=int(input('Enter temperature in degree:'))
if weather_temp<10:
    print('Cold, Wear a jacket')
elif 10<=weather_temp<=25:
    print('Pleasunt Weather')
elif 26<=weather_temp<=35:
    print('Weather is warm')
else:
    print('Very hot,Stay hydrated')