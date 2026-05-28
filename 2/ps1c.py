import math

a = 0
time = 0
current_savings = 0
r = 1+(0.04/12)

annual_salary = float(input("The starting annual salary: "))
monthly_salary = float(annual_salary) / 12
portion_saved = float(input("The portion of salary to be saved: "))
total_cost = float(input("Cost of your dream home: ")) * 0.25
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal:"))

while current_savings <= total_cost:
    if(time %6 == 0 and time != 0): ##Semi-anual raise. (Raise twice a year)
        annual_salary = annual_salary * (1 + semi_annual_raise)
        monthly_salary = annual_salary / 12
    current_savings = current_savings * r + monthly_salary * portion_saved
    time+=1

print("Months: "+ str(time))