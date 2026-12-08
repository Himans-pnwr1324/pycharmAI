try:
    with open('file2.txt', 'r') as f1:
        with open('copyContentOfFile2.txt', 'w') as f2:
            for line in f1:  # iterates line by line
                f2.write(line)
                print(line)
    print("File copied successfully!")

except FileNotFoundError:
    print("Source file not found.")

except Exception as e:
    print("An error occurred:", e)
