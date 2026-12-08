"""
SUMvalid = SUMtotal - SUMmultiply

Svalid = N(N+1)/2  -  5K*(K + 1))/2

n = int(input("Enter N: "))

# Total sum 1 to N
total_sum = n * (n + 1) // 2

# Count multiples of 5
k = n // 5

# Sum of multiples of 5
multiple_sum = 5 * k * (k + 1) // 2

# Final sum excluding multiples of 5
result = total_sum - multiple_sum

# Apply 300 condition
if result > 300:
    result = 276   # maximum safe value before crossing 300

print("Final sum is:", result)
"""
n = int(input("Enter N: "))

total = 0
i = 1

while i <= n and total <= 300:
    if i % 5 != 0:
        if total + i > 300:
# i=26: 26%5!=0, total+26=276≤300 → total=276, i=27
# i=27: 27%5!=0, total+27=303>300 → break loop (don't add 27)
            break
        total = total + i
    i = i + 1

# For n = 5:
# i=1: 1%5!=0, total+1=1≤300 → total=1
# i=2: 2%5!=0, total+2=3≤300 → total=3
# i=3: 3%5!=0, total+3=6≤300 → total=6
# i=4: 4%5!=0, total+4=10≤300 → total=10
# i=5: 5%5==0 → skip (total unchanged)
# i=6 > n → loop ends
# Output: 10

print(total)