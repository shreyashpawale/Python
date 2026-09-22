print("========================================")
print("       COLLEGE TRIP BUDGET PLANNER")
print("========================================")

destination = input("Enter trip destination: ")
students = int(input("Enter number of students: "))
days = int(input("Enter number of days: "))

travel_cost = float(input("Enter total travel/bus cost: Rs. "))
hotel_cost_per_room = float(input("Enter hotel cost per room: Rs. "))
rooms = int(input("Enter number of rooms: "))
food_cost_per_student = float(input("Enter food cost per student per day: Rs. "))
entry_charge = float(input("Enter entry/ticket charge per student: Rs. "))
other_expenses = float(input("Enter other expenses: Rs. "))
amount_collected = float(input("Enter amount collected from students: Rs. "))

# Calculations
total_hotel_cost = hotel_cost_per_room * rooms

total_food_cost = food_cost_per_student * students * days

total_entry_cost = entry_charge * students

total_trip_cost = travel_cost + total_hotel_cost + total_food_cost + total_entry_cost + other_expenses

cost_per_student = total_trip_cost / students

cost_per_student_per_day = total_trip_cost / (students * days)

remaining_amount = amount_collected - total_trip_cost

# Budget Report
print()
print("========================================")
print("       COLLEGE TRIP BUDGET PLANNER")
print("========================================")

print()
print("Destination       :", destination)
print("Students          :", students)
print("Number of Days    :", days)

print()
print("------------- EXPENSES ----------------")
print("Travel Cost       : Rs.", travel_cost)
print("Hotel Cost        : Rs.", total_hotel_cost)
print("Food Cost         : Rs.", total_food_cost)
print("Entry Tickets     : Rs.", total_entry_cost)
print("Other Expenses    : Rs.", other_expenses)
print("----------------------------------------")
print("TOTAL TRIP COST   : Rs.", total_trip_cost)
print("COST PER STUDENT  : Rs.", cost_per_student)
print("COST PER DAY      : Rs.", cost_per_student_per_day)

print()
print("Amount Collected  : Rs.", amount_collected)
print("Remaining Amount  : Rs.", remaining_amount)
print("========================================")
print("       HAVE A SAFE JOURNEY!")
print("========================================")

# Data types of selected variables
print()
print("------------- DATA TYPES --------------")
print("Destination type       :", type(destination))
print("Students type          :", type(students))
print("Days type              :", type(days))
print("Travel Cost type       :", type(travel_cost))
print("Total Trip Cost type   :", type(total_trip_cost))
print("========================================")