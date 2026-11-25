# a= int(input("Enter first num: "))
# b= int(input("Enter second num: "))
# c= int(input("Enter third num: "))

# if a>b and a>c:
#     print("a is greater")
# elif b>a and b>c:
#     print("b is greater")
# else:
#     print("c is greater")

# triangle
# def area(b,h):
#     return 0.5*b*h

# base=(float(input("Enter base: "))) 
# height=(float(input("Enter height: ")))

# print("Area of triangle is: ", area(base,height))


import re

password = input("Enter password: ")

pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@#$!%&*])[A-Za-z\d@#$!%&*]{8,}$'

if re.match(pattern, password):
    print("Valid Password")
else:
    print("Invalid Password")