### Q6:- Write a program that will tell the number of dogs and chicken are there
# when the user will provide the value of total heads and legs.
'''
For example:
Input:  heads -> 4 legs -> 12

Output: dogs -> 2 chicken -> 2
'''

total_heads = int(input('Enter number of heads: '))
total_legs = int(input('Enter number of legs: '))

dogs = abs((total_legs - (4 * total_heads))) // 2
chickens =(total_legs - (2 * total_heads)) // 2

# why 4 * total_heads // 2
''' 
4 are the total number of legs of animal and 2 is the difference of two animal legs basciallay the formula is below

animal(type) =  input_legs - specific_animal_total_legs * Total_heads_of_that_animal(type_like_dogs(4))
            ------------------------------------------------------------------------------------------------
                      difference_of_animal_legs(like 4 -2 = 2) ------> 4 of dog and 2 of chickens
'''

print(f"The legs of DOGS  is {dogs}")
print(f"The legs of CHICKENS is {chickens}")





