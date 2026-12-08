### `Problem 4`: Write a menu-driven program -
"""
1. cm to ft
2. km to miles
3. USD to INR
4. exit
"""
# 1 ft = 30.48 cm and for ft reciprocal of cm
def cm_ft(cm):
    ft = cm / 30.48
    return ft

# 1 km = 1.609 miles and for miles reciprocal of km
def km_miles(km):
    mile = km / 1.609
    return mile

# 1 usd = rate depends on time
def currency_converstion_rate(usd,current_inr_rate):
    inr = usd * current_inr_rate # current usd to inr rate
    return inr

while True:
    print("""
1. cm to ft
2. km to miles
3. USD to INR
4. exit
    """)
    choice = input("Enter choice: ")

    if choice =='1':
        cm = float(input("Enter unit(cm): "))
        unit = cm_ft(cm)
        print(f"the value of ft: {round(unit,2)}")   # x = 1.968503937 print(round(x, 2))   ==> 1.97

    if choice == '2':
        km = float(input("Enter kilo-meter: "))
        distance = km_miles(km)
        print(f"The distance in mile: {round(distance,2)}")

    if choice == '3':
        usd = float(input("Enter dollar: "))
        current_inr_rate = float(input("Enter Current inr :"))
        inr = currency_converstion_rate(usd,current_inr_rate)
        print(f"The dollar - inr now: {round(inr,2)}")

    if choice == '4':
        break
    else:
        print("Invalid Choice.")

