#### Q6:- Write a program that will tell the number of dogs and chicken are there
# when the user will provide the value of total heads and legs.
'''
For example:
Input:  heads -> 4 legs -> 12

Output: dogs -> 2 chicken -> 2

🙋🙋👇👇👇👇👇👇👇👇

lgorithm (logic, not code)

Count minimum legs assuming all animals have 2 legs

Subtract this from total legs to find extra legs

Each goat contributes exactly 2 extra legs

Divide extra legs by 2 to get number of goats

Remaining animals are humans
'''

# Input
heads = int(input("Enter total heads: "))
legs = int(input("Enter total legs: "))

# Step 1: minimum legs (if all were chickens)
# Each animal has at least 2 legs (chicken legs)
# So minimum possible legs = number of animals × 2
min_legs = heads * 2  # Example: 4 heads → 8 minimum legs

# Step 2: extra legs beyond minimum
# These extra legs MUST come from dogs because chickens can only have 2 legs
# Dogs have 4 legs (2 more than chickens)
extra_legs = legs - min_legs  # Example: 12 - 8 = 4 extra legs

# Step 3: find number of dogs
# Each dog contributes 2 extra legs compared to chickens
# So: number of dogs = extra legs ÷ 2
dogs = extra_legs // 2  # Example: 4 ÷ 2 = 2 dogs

# Step 4: remaining animals are chickens
# Total animals = dogs + chickens
# So chickens = total animals - dogs
chickens = heads - dogs  # Example: 4 - 2 = 2 chickens

# Step 5: (optional) verification
legs_from_dogs = dogs * 4  # 2 dogs × 4 legs = 8 legs
legs_from_chickens = chickens * 2  # 2 chickens × 2 legs = 4 legs
total_calculated_legs = legs_from_dogs + legs_from_chickens  # 8 + 4 = 12 legs

# Output
print("Dogs:", dogs)
print("Chickens:", chickens)
print("Total legs (verified):", total_calculated_legs)