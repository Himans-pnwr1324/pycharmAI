with open('file1.txt', 'r') as f:
    print(f.read())
    print(f.read(5))
    print(f.seek(0))
    print(f.readline(2))
    print(f.read())