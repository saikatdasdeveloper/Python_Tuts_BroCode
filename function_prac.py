from urllib.response import addbase


def fun():
    return 'Hello'

print(fun())


def arg_fun(name : str):
    print(f'Hi {name}, How are You doing?')

arg_fun('saikat')

# default args

def args_fun_2 (name : str = None):
    print(f'Hi {name}, How are You doing?')

args_fun_2()

#keyword_args
def cal_speed(distance:int, time : int):
    return distance/time

print(cal_speed(distance=1200, time=120))

# Arbitary keywords
# *args (No Key)
def args_fun (*a):
    print(a)
    for items in a:
        print(items, end=' ')


args_fun(1,2,3,4,87)

# *kwargs (keyword)
def kwargs_fun(**k):
    print(k)

    for items,value in k.items():
        print(f'{items} : {value}')


kwargs_fun(name = 'Saikat Das', address = 'Whitefield', city = 'Bangalore')

# Iterables

name =  'Saikat'

for letter in name:
    print(letter, end='-')

# Membership Operator
print()
print('n' in name)

# List comprehension

data = [23,46,59,78]

new_data = [datas * 2 for datas in data if datas < 50]
print(new_data)
