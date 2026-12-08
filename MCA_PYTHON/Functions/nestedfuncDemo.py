def f():
    def g():
        print('Inside of g called')
        #f() ❌❌❌
        '''will create a recusion error
        # and the inside of g called infnite time or infintie loop
        '''
    print('Inside of f called')
    g()  # Call g inside f

f() # ---> now the both func will be called and always should be same....
'''
output:
Inside of f called
Inside of g called
'''
# f() ---> work
# g() ---> never work
'''
output:
g()
 ^
NameError: name 'g' is not defined
'''