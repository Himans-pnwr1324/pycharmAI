class DoorAgent:
    def __init__(self):
        self.__is_locked = True
        self.__password = '1234'

        # if you like above     def __init__(self,password): passing password inside the constructor then in calling you must
        # pass the argument
        # inside the door at the time of object creation like this below
        # def __init__(self, password)
        # agent = DoorAgent('1234')  you have to pass the argument
        # else do nothing and pass only self inside the constructor and call method normally and do like this of method is like
        #     def __init__(self):
        #     agent = DoorAgent() #object of class
        #     agent.unlock()
    def unlock(self):
        if self.__is_locked:
            password = input('Enter the password: ')

            if password == self.__password:
                self.__is_locked = False
                print('Door is unlocked')
            else:
                print('Incorrect password, Door remains locked')
        else:
            print('The door is already unlocked')


agent = DoorAgent()  # object of class
agent.unlock()      # calling method or behaviour of class using object ---> agent calling class behaviour
