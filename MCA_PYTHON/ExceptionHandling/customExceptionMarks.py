# Define custom exceptions
class NegativeMarksError(Exception):
    """Raised when marks are less than 0"""
    pass

class MarksOutOfRangeError(Exception):
    """Raised when marks are greater than 100"""
    pass

# Input and validation
try:
    marks = float(input("Enter the student's marks: "))

    if marks < 0:
        raise NegativeMarksError("Marks cannot be negative!")
    elif marks > 100:
        raise MarksOutOfRangeError("Marks cannot be greater than 100!")
    else:
        print("Valid Marks")

# Handle specific custom exceptions
except NegativeMarksError as ne:
    print("Error:", ne)
except MarksOutOfRangeError as me:
    print("Error:", me)
# Handle other input errors, e.g., non-numeric input
except ValueError:
    print("Error: Please enter a valid number!")