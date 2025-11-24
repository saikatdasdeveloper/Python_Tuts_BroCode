# Find the compound interest given P, R, T.

prn = int(input('Enter Principal: '))
rate = int(input('Enter Rate in Percentage: '))
time = int(input('Enter Time: '))
amt = prn * (1 + rate/100) ** time
cp = amt-prn
print(f'The Amount: {amt:.2f}')
print(f'The Compound Interest: {cp:.2f}')

# Calculate the hypotenuse of a triangle.

a = float(input('Enter Value of A Side Of Triange: '))
b = float(input('Enter Value of B Side Of Triange: '))

sum = (a**2) + (b**2)
hypo_tri = sum ** 0.5
print(f'Hypotenuse Of a Triangle: {hypo_tri :.2f}')

# Check if a number is even without using %. ******** (Bitwise)
in_val = int(input('Enter a Number '))
print('Number is Even' if (in_val & 1) == 0 else 'Number is ODD')

