number = input("Enter a whole number: ")
digit_sum = sum(int(digit) for digit in number if digit.isdigit())

print("Sum of digits:", digit_sum)