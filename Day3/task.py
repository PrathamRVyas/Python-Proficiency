#If else conditionals

# height = int(input("Enter your height!"))

# if height >= 120:
#     age = int(input("enter your age!"))
#     print("Can ride")
#     if age < 12:
#         print("You pay 5$")
#     elif age <= 18:
#         print("You pay 7$")
#     else:
#         print("You pay 12$")
# else:
#     print("Cannot ride")

# number = int(input("Enter the number:"))

# if number % 2 == 0:
#   print("Number is even!")
# else:
#   print("Number is odd!")

print("Welcome to Python Pizza Deliverables!")

size = input("What size pizza do you want? S, M or L:")

pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")

extra_cheese = input("Do you want extra cheese? Y or N: ")

bill = 0

if size == "S":
  bill += 15
  if pepperoni == "Y":
    bill += 2
elif size == "M":
  bill += 20
  if pepperoni == "Y":
    bill += 3
elif size == "L":
  bill += 25
  if pepperoni == "Y":
    bill += 3
if extra_cheese == "Y":
  bill += 1


print(f"Your final bill is: ${bill}")






