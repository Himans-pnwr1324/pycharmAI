a, b = 0, 1
n = int(input("Enter a number: "))

second_last = 0
last = 0

print("Fibonacci series:")

for i in range(n):
    print(a, end=' ')
    second_last = last
    last = a
    next = a + b
    a = b
    b = next

print("\n")
print(f"second last {second_last} and last {last} = {second_last + last}")
