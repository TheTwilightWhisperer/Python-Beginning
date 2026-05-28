import math

a = 0
time = 0
total_cost = 0
current_savings = 0
annual_salary = 0
monthly_salary = annual_salary / 12
portion_saved = 0
r = 0.04

annual_salary = int(input("The starting annual salary: "))
monthly_salary = int(annual_salary) / 12
portion_saved = float(input("The portion of salary to be saved: "))
total_cost = int(input("Cost of your dream home: ")) * 0.25

while current_savings <= total_cost:
    current_savings = current_savings * (1 + r/12) + monthly_salary * portion_saved
    time+=1

print("Months: "+ str(time))