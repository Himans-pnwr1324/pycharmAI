### Q8:- Given the first 2 terms of an Arithmetic Series.Find the Nth term of the series.
# Assume all inputs are provided by the user.

# Problem: Given first 2 terms of an AP, find the Nth term.
# Input: a1 (first term), a2 (second term), n (term number)
# Output: nth term (an)

# AP definition: Difference between consecutive terms is constant.
# This constant difference is called common difference (d)

# Step 1: Find common difference
# d = a2 - a1

# Step 2: Use nth term formula
# an = a1 + (n - 1) * d

a1 = int(input("Enter first term of AP: "))
a2 = int(input("Enter second term of AP: "))
n = int(input("Enter which term you want (n): "))

d = a2 - a1
an = a1 + (n - 1) * d

print("The", n, "th term is:", an)



# Example:
# a1 = 4, a2 = 7, n = 5
# d = 7 - 4 = 3
# an = 4 + (5 - 1) * 3 = 16

# Final: Use these two formulas to solve any AP nth term problem
