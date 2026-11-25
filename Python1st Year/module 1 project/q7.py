from functools import reduce
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x**2, numbers))
even = list(filter(lambda x: x % 2 == 0, numbers))
product = reduce(lambda x, y: x * y, numbers)

print("Squares:", squares)
print("Even numbers:", even)    
print("Product of all numbers:", product)                  