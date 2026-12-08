def g(x):
    def h():
        x = 'abc'  # This creates a NEW x local to h only. Does NOT affect g's x.

    x = x + 1  # g's x becomes 4 (3 + 1)
    print('in g(x): x = ', x)  # Prints "in g(x): x = 4"

    h()  # Creates then discards h's local x. g's x stays 4.

    return x  # Return g's current x value (which is 4) to caller


'''
Flow when executed:
1. Global x = 3
2. g(x) is called with value 3
3. Inside g:
   - Parameter x gets 3
   - x = x + 1 → x becomes 4
   - Print shows x = 4
   - h() creates its own x = 'abc', but g's x stays 4
   - return x sends 4 back
4. z = g(x) → z becomes 4
5. Global x remains 3
'''

x = 3
z = g(x)

print(x)  # Output: 3 (global x unchanged)
print(f'the value of Z is : {z}')  # Output: 4 (returned from g)

'''
Complete output:
in g(x): x =  4
3
the value of Z is : 4
'''