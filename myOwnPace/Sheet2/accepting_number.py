# Program to accept numbers until user enters 0
# Then display sum and average

total = 0
count = 0

while True:
    num = int(input("Enter a number (0 to stop): "))

    if num == 0:
        break

    total = total + num
    count = count + 1

# Calculate average (avoid division by zero)
if count > 0:
    average = total / count
    print(f"Sum = {total}")
    print(f"Average = {average}")
else:
    print("No numbers were entered")