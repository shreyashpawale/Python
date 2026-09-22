print("========================================")
print("          COLLEGE CANTEEN BILL")
print("========================================")

#inpute
name = input("Enter Customer Name: ")
prn = input("Enter PRN: ")

sandwich = int(input("Enter quantity of Sandwiches: "))
pizza = int(input("Enter quantity of Pizzas: "))
tea = int(input("Enter quantity of Teas: "))
cold_drink = int(input("Enter quantity of Cold Drinks: "))


#fix prize 
sandwich_price = 50
pizza_price = 100
tea_price = 15
cold_drink_price = 30

sandwich_cost = sandwich * sandwich_price
pizza_cost = pizza * pizza_price
tea_cost = tea * tea_price
cold_drink_cost = cold_drink * cold_drink_price

total_items = sandwich + pizza + tea + cold_drink

total_bill = sandwich_cost + pizza_cost + tea_cost + cold_drink_cost

gst=total_bill*0.05
final_bill=total_bill+gst

average_cost = total_bill / total_items

amount_paid = float(input("Enter Amount Paid: "))

balance = amount_paid - total_bill

print()
print("====================================")
print("          COLLEGE CANTEEN BILL")
print("====================================")
print("Customer Name :", name)
print("PRN           :", prn)

print()
print("Sandwich      : Rs.", sandwich_cost)
print("Pizza         : Rs.", pizza_cost)
print("Tea           : Rs.", tea_cost)
print("Cold Drink    : Rs.", cold_drink_cost)

print("----------------------------------------")
print("Total Items   :", total_items)
print("Total Bill    : Rs.", total_bill)
print("GST(5%) :Rs.",gst)
print("final bill:Rs",final_bill)
print("Average Cost  : Rs.", average_cost)


print()
print("Amount Paid   : Rs.", amount_paid)
print("Balance       : Rs.", balance)
print("===================================")
print("       THANK YOU! VISIT AGAIN")
print("===================================")

#Display data type
print()
print("Data Types:")
print("Name type          :", type(name))
print("PRN type           :", type(prn))
print("Sandwich quantity  :", type(sandwich))
print("Amount paid type   :", type(amount_paid))