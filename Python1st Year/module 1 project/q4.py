marks=int (input("Enter your marks: "))
if marks>=90:
    print("Grade: A")       
else:
    if marks>=75:
        print("Grade: B")
    elif marks>=60:
        print("Grade: C")
    elif marks>=50:     
        print("Grade: D")
    else:
        print(" Fail")
    