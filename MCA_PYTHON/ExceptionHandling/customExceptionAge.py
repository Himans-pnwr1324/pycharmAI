# Define custom exceptions
class InvalidInputError(Exception):
    """Raised when input cannot be converted to integer"""
    pass


class AgeOutOfRangeError(Exception):
    """Raised when age is not in the valid range 0-120"""
    pass


# Main program
try:
    user_input = int(input("Enter your age: "))

    try:
        age = int(user_input)
    except ValueError as ve:
        # Raise custom exception from original ValueError
        raise InvalidInputError("Input must be an integer!") from ve

    # Check age range
    if age < 0 or age > 120:
        raise AgeOutOfRangeError("Age must be between 0 and 120!")

    print(f"Success! Your age is {age}.")

# Handle custom exceptions
except InvalidInputError as ie:
    print("Error:", ie)
except AgeOutOfRangeError as ae:
    print("Error:", ae)


