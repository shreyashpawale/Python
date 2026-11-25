a=float(input ("Enter the first number: "))
b=float(input ("Enter the second number: "))
c=float(input ("Enter the third number: ")) 
op=input("Enter the operator (+, -, *, /): ")

if op =="+":
    result =( a + b )
    print("The sum is:", result)    

elif op =="-":
    result =( a - b )
    print("The difference is:", result)

elif op =="*":
    result =( a * b )
    print("The product is:", result)

elif op =="/":
    if b != 0:
       print(a/b)
    else:
         print("cantnot divide by zero")

else:
    print("Invalid operator")