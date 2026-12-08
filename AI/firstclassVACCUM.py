def vacuum_world_agent():
    location = input("Enter starting location (A or B): ").upper()
    A = int(input("Enter status of room A (1 = Dirty, 0 = Clean): "))
    B = int(input("Enter status of room B (1 = Dirty, 0 = Clean): "))

    cost = 0

    # Loop runs ONLY while at least one room is dirty
    while A == 1 or B == 1: # this tell the condition or haalaat of rooms saaf or ganda
        # this for when atleast one room is dirty

        # If agent is on a dirty room, clean it first
        if location == 'A' and A == 1:
            print("Action: Clean A")
            A = 0              # A becomes clean
            cost += 1

        elif location == 'B' and B == 1:
            print("Action: Clean B")
            B = 0              # B becomes clean
            cost += 1

        # If current rooms is clean, move toward the dirty room
        #this tell when you cleaned both the room now moving towards the another dirty rooms ...
        #and this do the working of when we input Location is A and a == 0 and b == 0.. automatically

        elif location == 'A' and B == 1:
            print("Action: Move A → B")
            location = 'B'
            cost += 1

        elif location == 'B' and A == 1:
            print("Action: Move B → A")
            location = 'A'
            cost += 1

    # When A == 0 and B == 0, loop stops automatically
    print("\nGoal Reached")
    print("Both rooms are clean (A = 0, B = 0)")
    print("Total Cost:", cost)


vacuum_world_agent()
