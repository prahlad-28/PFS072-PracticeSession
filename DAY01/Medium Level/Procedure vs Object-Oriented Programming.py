##6. Procedural vs Object-Oriented Programming
##Question: Write two Python programs to calculate the area of a rectangle.
##• Program 1: Use a procedural programming approach.
##• Program 2: Use an object-oriented programming approach.
##Compare both programs and explain how the code is organized.
##Concepts to Use:
##• Variables
##• User-defined functions
##• Function calling
##• Classes and objects
##• Attributes
##• Methods
##• Procedural programming
##• Object-oriented programming

print("Procedural Programming")

def area(length,width):
    return length*width

length=4
width=8
result=area(length,width)
print(result)

print("Object-Oriented Programming")

class Rectangle:
    def area(self):
        return self.length*self.width

r=Rectangle()
r.length=4
r.width=6

print(r.area())

