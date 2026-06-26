# TIP Calculator

print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $"))

tip = int(input("How much tip will you like to give? 10, 12 or 15? "))

final_bill = bill + (bill * (tip/100))

people = int(input("How many people to split the bill?"))

pp = final_bill / people

round(pp,2)

print(f"Each person should pay: {pp}")