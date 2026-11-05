nums = [7, 3, 6, 2, 9]

sq = list(map(lambda a: a * a, nums))
print("Square values:", sq)

even_nums = list(filter(lambda a: a % 2 == 0, nums))
print("Even numbers:", even_nums)

marks = [("shreyash", 72), ("haji", 88), ("shreyansh", 65)]
marks.sort(key=lambda a: a[1])

print("Marks in order:", marks)