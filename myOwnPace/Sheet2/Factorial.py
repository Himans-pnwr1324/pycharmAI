"""
n = int(input("Enter a number: "))
fact = 1
for i in range(1,n+1):
    fact = fact * i

print("the factorial of number is : ",fact)
"""

# Reverse an Integer..
n = int(input("Enter a number: "))
#rev = n[::-1] # this will not work with interger only for string

rev = 0
while(n>0):
    rem = n%10
    rev = rev * 10 + rem
    n = n//10

print(rev)

print("The reverse of number: ",rev)