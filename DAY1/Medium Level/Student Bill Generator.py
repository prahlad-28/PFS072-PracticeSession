##4. Shopping Bill Generator
##Question: Write a Python program to generate a shopping bill for five products. Accept the product
##names, quantities and prices from the user. Calculate the individual product costs and display the final
##bill amount.
##Concepts to Use:
##• Variables
##• Strings and numeric data types
##• input() function
##• Type conversion
##• Arithmetic operators
##• Multiplication and addition
##• Output formatting

print("Shopping Bill Generator")
p1_name=input("Product Name:")
p1_quantity=int(input("Quantity:"))
p1_price=int(input("Price:"))
p2_name=input("Product Name:")
p2_quantity=int(input("Quantity:"))
p2_price=int(input("Price:"))
p3_name=input("Product Name:")
p3_quantity=int(input("Quantity:"))
p3_price=int(input("Price:"))
p4_name=input("Product Name:")
p4_quantity=int(input("Quantity:"))
p4_price=int(input("Price:"))
p5_name=input("Product Name:")
p5_quantity=int(input("Quantity:"))
p5_price=int(input("Price:"))


price1=p1_quantity*p1_price
price2=p2_quantity*p2_price
price3=p3_quantity*p3_price
price4=p4_quantity*p4_price
price5=p5_quantity*p5_price
print("Individual Prices")
print(p1_name,"-",price1)
print(p2_name,"-",price2)
print(p3_name,"-",price3)
print(p4_name,"-",price4)
print(p5_name,"-",price5)

final_billamount=price1+price2+price3+price4+price5
print("Final Bill Amount:",final_billamount)

