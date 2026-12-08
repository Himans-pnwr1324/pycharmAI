# Profit or Loss Calculator

# Take input from user
cost_price = float(input("Enter Cost Price (CP): "))
selling_price = float(input("Enter Selling Price (SP): "))

ct  = cost_price
st = selling_price

# Determine Profit, Loss or No Profit/No Loss
if st > ct:
    profit = st - ct
    print(f"Profit of {profit}")
elif st < ct:
    loss = ct - st
    print(f"Loss of {loss}")
else:
    print("No Profit, No Loss")
