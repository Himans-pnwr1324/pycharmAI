### Q3:- Take 2 numbers as input from the user.
# Write a program to swap the numbers without using any special python syntax.

x = int(input('Enter a number : '))
y = int(input('Enter another number: '))

x = x + y
y = x - y
x = x - y

print(f'The swapped value x is {x}')
print(f'The swapped value y is {y}')

'''
def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b

x = int(input('Enter a number: '))
y = int(input('Enter another number: '))

x, y = swap(x, y)

print(f'The swapped value x is {x}')
print(f'The swapped value y is {y}')

'''