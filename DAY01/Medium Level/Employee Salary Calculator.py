##5. Employee Salary Calculator
##Question: Write a Python program to collect employee ID, name, department and basic salary. Calculate
##HRA (20% of basic salary), DA (10% of basic salary) and gross salary. Display the complete employee
##salary details.
##Concepts to Use:
##• Variables
##• Integer, float and string data types
##• User input
##• Type conversion
##• Arithmetic operators
##• Percentage calculations
##• Output formatting
print("Employee Salary Calculator")
emp_name=input("Enter Name:")
emp_id=int(input("Enter Id:"))
emp_dept=input("Enter Department:")
emp_bsal=float(input("Enter Basic Salary:"))

hra=20*emp_bsal/100
da=10*emp_bsal/100
gross_sal=emp_bsal+hra+da
print("Employee Name:",emp_name)
print("Employee Id:",emp_id)
print("Employee Department:",emp_dept)
print("Employee Basic Salary:",emp_bsal)
print("HRA:",hra)
print("DA:",da)
print("Gross Salary:",gross_sal)

