import random


print("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.")

users_choice = int(input("Enter your choice:"))

if users_choice == 0:
  print("You chose Rock")
elif users_choice ==1:
  print("You chose Paper")
else:
  print("You chose Scissors")

computers_choice = random.randint(0,2)


if computers_choice == 0:
  print("Computer chose Rock")
elif computers_choice == 1:
  print("Computer chose Paper")
else:
  print("Computer chose Scissors")


if users_choice == computers_choice:
  print("Game Tied")

if users_choice == 0 and computers_choice == 1:
  print("You Lose")
elif users_choice == 0 and computers_choice == 2:
  print("You Win")

if users_choice == 1 and computers_choice == 2:
  print("You Lose")
elif users_choice == 1 and computers_choice == 0:
  print("You Win")

if users_choice == 2 and computers_choice == 0:
  print("You Lose")
elif users_choice == 2 and computers_choice == 1:
  print("You Win")





