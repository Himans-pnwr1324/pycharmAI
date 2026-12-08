### `Problem 1`: Write a program that will give you in hand monthly salary.
# after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:

"""Salary(Lakhs) : Tax(%)

*   Below 5 : 0%
*   5-10 : 10%
*   10-20 : 20%
*   aboove 20 : 30%
"""
# Input annual CTC
# Input CTC
salary = float(input("Enter your annual CTC (in rupees): "))

# Deduction percentages
hra_percent = 0.10
da_percent = 0.05
pf_percent = 0.03

# Progressive tax calculation
tax = 0
# tax += (min(salary, slab_upper_limit) - slab_lower_limit) * slab_rate
if salary > 2000000:  # Above 20 L → 30%
    tax += (salary - 2000000) * 0.30

if salary > 1000000:  # 10-20 L → 20%
    # tax += (min(salary, slab_upper_limit) - slab_lower_limit) * slab_rate
    tax += (min(salary, 2000000) - 1000000) * 0.20

if salary > 500000:   # 5-10 L → 10%
    tax += (min(salary, 1000000) - 500000) * 0.10

# Below 5 L → 0% tax, already handled (no addition needed)
# Below 5 L → 0% tax, no addition needed
if salary <= 500000:
    tax += 0 # Explicitly handled

# Other deductions
hra = salary * hra_percent
da = salary * da_percent
pf = salary * pf_percent

# deductions
deduction = hra + da + pf
print(f"Tax amount is: {tax}")

total_deduction = tax + deduction
print(f"Tax: ₹{tax:.2f}, Other deductions: ₹{deduction:.2f}, Total deduction =  ₹{total_deduction:.2f}\n")


# Annual and monthly in-hand salary
annual_inhand = salary - total_deduction
monthly_inhand = annual_inhand / 12

# Output
print("Annual in-hand salary: ₹", round(annual_inhand, 2))
print("Monthly in-hand salary: ₹", round(monthly_inhand, 2))
