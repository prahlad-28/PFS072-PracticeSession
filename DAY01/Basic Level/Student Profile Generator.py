##3. Personal Profile Generator
##Question: Write a Python program to collect personal details from a user and display them in a properly
##formatted profile.
##Concepts to Use:
##• Variables
##• String data type
##• input() function
##• String concatenation
##• print() function
##• Basic output formatting
print("Personal profile generator")

name = input("Enter User Name:")
age = int(input("Enter the age: "))
gender = input("Enter Your Gender: ")
qualification = input("Enter Your Qualification: ")
college = input("Enter Your College Name: ")
branch = input("Enter Your Branch: ")
city = input("Enter Your City: ")
email = input("Enter Your Email: ")
phone = int(input("Enter Your Phone Number: "))
hobby = input("Enter Your Hobby: ")

print("Name          : " + name)
print("Age           : " + age)
print("Gender        : " + gender)
print("Qualification : " + qualification)
print("College       : " + college)
print("Branch        : " + branch)
print("City          : " + city)
print("Email         : " + email)
print("Phone Number  : " + phone)
print("Hobby         : " + hobby)
