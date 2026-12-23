# Employee Payroll Calculator
def calculate_hra(basic_salary):
    return basic_salary * 0.20
def calculate_da(basic_salary):
    return basic_salary * 0.10
def calculate_pf(basic_salary):
    return basic_salary * 0.12

employee_id = input("Enter Employee ID: ")
employee_name = input("Enter Employee Name: ")
basic_salary = float(input("Enter Basic Salary: "))

hra = calculate_hra(basic_salary)
da = calculate_da(basic_salary)
pf = calculate_pf(basic_salary)
if basic_salary > 30000:
    special_allowance = basic_salary * 0.05
else:
    special_allowance = 0
gross_salary = basic_salary + hra + da + special_allowance
net_salary = gross_salary - pf
print("\nEMPLOYEE PAYROLL SUMMARY ")
print("Employee ID:", employee_id)
print("Employee Name:", employee_name)
print("\nSalary Details ")
print("Basic Salary: Rs.", basic_salary)
print("\nAllowances ")
print("HRA (20%): Rs.", hra)
print("DA (10%): Rs.", da)
print("Special Allowance: Rs.", special_allowance)
print("\nDeductions")
print("PF (12%): Rs.", pf)
print("\nFinal Salary")
print("Gross Salary: Rs.", gross_salary)
print("Net Salary:Rs.", net_salary)

