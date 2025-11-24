# Take user input for name and greet them.

name = input('Enter a Name: ')

print(f'Hi {name}, Happy New Year 2026. Hope This Year Filled with Joy')

# Take 3 numbers and print their average.

a = int(input('Enter Number A: '))
b = int(input('Enter Number B: '))
c = int(input('Enter Number C: '))
print(f'Average: {((a+b+c)/3)}')

# Ask user for radius and calculate area of a circle.
radius = float(input('Enter Radius of the Circle: '))
area = 3.14*radius**2
print(f'The Area of the Circle: {area}')

# Input two numbers; swap them without a third variable.
a = int(input('Enter a Number: '))
b = int(input('Enter another Number: '))
print(f'Number before swapping {a,b}')
a,b = b,a
print(f'Number after Swapping {a,b}')
