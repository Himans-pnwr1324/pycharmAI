import matplotlib.pyplot as plt

# Days of the week
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

max_temps = []
min_temps = []

print("Enter temperatures for one week:")

for i in range(7):
    print(f"\n{days[i]}:")
    max_val = float(input("  Maximum temperature (°C): "))
    min_val = float(input("  Minimum temperature (°C): "))
    max_temps.append(max_val)
    min_temps.append(min_val)

# Plot both lines
plt.plot(days, max_temps, marker='o', color='red', label='Max Temp')
plt.plot(days, min_temps, marker='s', color='blue', label='Min Temp')

# Add title and labels
plt.title('Weekly Temperature Variation', fontsize=14)
plt.xlabel('Days', fontsize=12)
plt.ylabel('Temperature (°C)', fontsize=12)
plt.legend()
plt.grid(True)

plt.show()