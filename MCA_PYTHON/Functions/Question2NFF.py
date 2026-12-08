def g(x):  # LINE 1: g defined, gets x=3 when called
    def h(x):  # LINE 2: h defined (not run yet)
        x = x + 1  # LINE 3: h's x increases by 1
        print('in h(x) : x = ', x)  # LINE 4: prints h's x

    x = x + 1  # LINE 6: g's x: 3→4
    print('in g(x) : x = ', x)  # LINE 7: prints "in g(x): 4"
    h(x)  # LINE 8: calls h(4) → h gets 4, makes it 5
    return x  # LINE 9: returns g's x (still 4)


x = 3  # Global x = 3
z = g(x)  # Calls g(3), gets 4 back → z = 4
print('in main program scope of x : ', x)  # Prints global x = 3
print('in main program scope of z : ', z)  # Prints z = 4
'''
# INSIDE g(3):
# LINE 6: x = 3+1 → 4 - EXECUTED
# LINE 7: print → "in g(x): 4" - EXECUTED
# LINE 8: Call h(4) - EXECUTING NOW

# INSIDE h(4):
# LINE 3: x = 4+1 → 5 - EXECUTED
# LINE 4: print → "in h(x): 5" - EXECUTED
# h ends, returns to g

# BACK IN g:
# LINE 9: return 4 - EXECUTED
# g ends

# BACK TO GLOBAL:
# z = 4 - EXECUTED
'''

