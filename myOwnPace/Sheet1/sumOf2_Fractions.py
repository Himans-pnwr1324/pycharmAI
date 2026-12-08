### Q9:- Given 2 fractions, find the sum of those 2 fractions.
# Take the numerator and denominator values of the fractions from the user.

sum = 0

a, b = map(int, input("Enter Fraction One (a b): ").split(','))
c,d =  map(int, input("Enter Fraction One (c,d): ").split(','))

'''
 let fraction one =   a                  c
                     ---         +      ---
                      b                  d
                
  formula =  a * d + b * c
            -------------------
                   b * d
'''

sum = (a * d + b * c) / (b * d)

print('The sum is : ', sum)