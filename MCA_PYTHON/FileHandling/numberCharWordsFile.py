countwords = 0
countline = 0
countchar = 0

with open('file2.txt', 'r') as f:
    for line in f:
        countline += 1
        countchar += len(line)  # includes newline characters
        words = line.split()
        countwords += len(words)

print("Number of lines:", countline)
print("Number of words:", countwords)
print("Number of characters:", countchar)
