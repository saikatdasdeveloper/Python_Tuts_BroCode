# Create variables to store a student’s name, age, and percentage. Print them with proper formatting.

name = 'Saikat'
age = 25
percentage_cgpa = 80.6

print(f'Hi {name}, You are {25} Years Old, Graduated with {percentage_cgpa}% in B.Tech')

# Convert a floating value to integer and observe the difference.
float_val = 34.454
print(int(float_val)) #Take Base Val

# Write a program to accept two numbers as strings and add them as numbers, not strings.
add_a = input('Enter a Number: ')
add_b = input('Enter second number: ')
sum = int(add_a) + int(add_b)
print(sum)

# Convert a temperature in Celsius to Fahrenheit using type casting
celsius_in = input('Enter the Temp in *C: ')
celsius_float = float(celsius_in)

fahrenheit_cal = (celsius_float * 1.8)+32
print(fahrenheit_cal)

