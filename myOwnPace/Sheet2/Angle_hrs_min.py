H = int(input("Enter hour: "))
M = int(input("Enter minutes: "))

# Convert hour to 12-hour format
H = H % 12

# Calculate angles
minute_angle = 6 * M
hour_angle = (30 * H) + (0.5 * M)

# Find difference
angle = abs(hour_angle - minute_angle)

# Find minimum angle
min_angle = min(angle, 360 - angle)

# Print floor value
print(int(min_angle))
