### `Problem 2`: Write a program that take a user input of three angles and will find out whether it can form a triangle or not.
## angle a,b,c

a,b,c = map(int,input('Enter 3 sides of an Trianle: ').split(","))

if a>0 and b>0 and c>0 and (a + b + c == 180):
    print("The angle can form a triangle.")
else:
    print('The angle cannot form a triangle.')
