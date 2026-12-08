file_path = r'C:\\Users\\hpanw\\Documents\\file2.txt'  # Use your actual file name

try:
    with open(file_path, 'r') as f:
       data = f.read()
       print(data)# strip() removes newline characters
except FileNotFoundError:
    print("File not found. Please check the path.")
except Exception as e:
    print("Error:", e)
