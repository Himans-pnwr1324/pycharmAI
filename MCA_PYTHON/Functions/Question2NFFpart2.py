def g(x):
    def h(x):
        x = x + 1
        print('in h(x) : x = ', x)

    #calling first the h(x) function and now see the change in output is
    h(x)
    '''
in h(x) : x =  4
in g(x) : x =  4
    '''
    x = x + 1
    print('in g(x) : x = ', x)
    return x
x = 3
z = g(x)

print('in main program scope of x : ', x)
print('in main program scope of z : ', z)
'''
in main program scope of x :  3
in main program scope of z :  4
'''