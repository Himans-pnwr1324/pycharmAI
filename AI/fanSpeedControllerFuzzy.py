# Traditional Fuzzy Logic - Smart Fan Speed Controller
# Temperature Range: LOW (0-20°C), MEDIUM (20-40°C), HIGH (40-60°C)

def fan_speed(temp):
    # FUZZIFICATION - Using defined temperature ranges
    # LOW: 0°C to 20°C
    # MEDIUM: 20°C to 40°C
    # HIGH: 40°C to 60°C

    low = max(0, min(1, (20 - temp) / 20))
    medium = max(0, min(1, (temp - 20) / 20, (40 - temp) / 20))
    high = max(0, min(1, (temp - 40) / 20))

    # RULES
    slow = low * 20
    moderate = medium * 60
    fast = high * 100

    # DEFUZZIFICATION
    total = low + medium + high
    if total == 0:
        return 20

    speed = (slow + moderate + fast) / total
    return round(speed)


# TEST
print("SMART FAN SPEED CONTROLLER")
print("Temperature Ranges: LOW(0-20) MEDIUM(20-40) HIGH(40-60)")
print("-" * 50)

temp = float(input("Enter temperature (°C): "))
speed = fan_speed(temp)

print(f"Temperature: {temp}°C")
print(f"Fan Speed: {speed}%")