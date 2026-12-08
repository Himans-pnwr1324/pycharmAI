### Q5:- Write a program to find the simple interest
# when the value of principle, rate of interest and time period is provided by the user.

'''si = (p*r*t)/100'''

principle = int(input("Enter principle amount: "))
rate = int(input('Enter rate: '))
time = int(input('Enter time: '))

si = (principle*rate*time)/100
print(si)
