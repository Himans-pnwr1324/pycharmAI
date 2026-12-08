# Custom exception for insufficient balance
class InsufficientFundsError(Exception):
    pass


# Custom exception for invalid transfer amount
class InvalidAmountError(Exception):
    pass


# Function to transfer money
def transfer_funds(source_balance, target_balance, transfer_amount):
    # Check if transfer amount is zero or negative
    if transfer_amount <= 0:
        raise InvalidAmountError("Transfer amount must be greater than zero.")

    # Check if source account has enough money
    if transfer_amount > source_balance:
        raise InsufficientFundsError("Insufficient balance in source account.")

    # Deduct amount from source account
    source_balance = source_balance - transfer_amount

    # Add amount to target account
    target_balance = target_balance + transfer_amount

    # Return updated balances
    return source_balance, target_balance


# -------- Main Program --------
try:
    # Input account balances
    source_balance = float(input("Enter source account balance: "))
    target_balance = float(input("Enter target account balance: "))

    # Input transfer amount
    transfer_amount = float(input("Enter transfer amount: "))

    # Call function to transfer money
    source_balance, target_balance = transfer_funds(
        source_balance,
        target_balance,
        transfer_amount
    )

    # Display success message and final balances
    print("\nTransfer successful!")
    print("Final Source Account Balance:", source_balance)
    print("Final Target Account Balance:", target_balance)

# Handle invalid transfer amount
except InvalidAmountError as error:
    print("Error:", error)

# Handle insufficient funds
except InsufficientFundsError as error:
    print("Error:", error)

# Handle wrong input (non-numeric values)
except ValueError:
    print("Error: Please enter valid numeric values.")
