print("Can you wear shorts today? Let's find out using the temperature checker!")
import random
number = random.randint(1, 40)
print("The temperature for today is:", number)

if number <= 20:
    print("It is too cold outside. You cannot wear shorts.")
else:
    print("It is warm outside. You can wear shorts.")