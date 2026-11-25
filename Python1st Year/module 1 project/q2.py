n=int(input("Enter a number: "))
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == n:
    print(n, "is an Armstrong number.")
else:
    print(n, "is not an Armstrong number.") 