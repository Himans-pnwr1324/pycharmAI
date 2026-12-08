# Vacuum cleaner problem

def vaccum_World():
    goal_state = {'A': '0', 'B': '0'}
    cost = 0

    location_input = input('Enter the location to place the vaccum cleaner (A or B): ').upper()
    status_input = input('Enter the status of ' + location_input +': ' )
    status_input_comple = input('Enter the status of another room (second room): ')

    print('Initial location status ' + str({'A': status_input if location_input == 'A' else status_input_comple,
                                           'B': status_input if location_input == 'B' else status_input_comple}))

    if location_input == 'A':
        print('Vaccum is placed in location A')

        if status_input == '1':
            print('Location A is Dirty')
            cost += 1
            print('Cost of Cleaning A ' + str(cost))

        if status_input_comple == '1':
            print('Moving to location B')
            cost += 1
            print('Cost of moving right ' + str(cost))

            print('Location B is Dirty')
            cost += 1
            print('Cost of Cleaning B ' + str(cost))
        else:
            print('No Action on B')

    elif location_input == 'B':
        print('Vaccum is placed in location B')

        if status_input == '1':
            print('Location B is Dirty')
            cost += 1
            print('Cost of Cleaning B ' + str(cost))

        if status_input_comple == '1':
            print('Moving to location A')
            cost += 1
            print('Cost of moving left ' + str(cost))

            print('Location A is Dirty')
            cost += 1
            print('Cost of Cleaning A ' + str(cost))
        else:
            print('No Action on A')

    else:
        print('Invalid location entered')

    print('Final State ' + str(goal_state))
    print('Total Cost ' + str(cost))

vaccum_World()