##2. Student Marks Calculator
##Question: Write a Python program to calculate the total marks and average marks of a student in five
##subjects. Display the student name, individual subject marks, total marks and average marks.
##Concepts to Use:
##• Variables
##• Integer and float data types
##• input() function
##• Type conversion using int() and float()
##• Arithmetic operators
##• print() function
print("Student Marks Calculator")

name=input("Enter Student Name: ")
s1=int(input())
s2=int(input())
s3=int(input())
s4=int(input())
s5=int(input())
total_marks=s1+s2+s3+s4+s5
avg_marks=total_marks/5

print("Name:",name)
print("Subject1:",s1)
print("Subject2:",s2)
print("Subject3:",s3)
print("Subject4:",s4)
print("Subject5:",s5)
print("Total Marks:",total_marks)
print("Average Marks:",avg_marks)






