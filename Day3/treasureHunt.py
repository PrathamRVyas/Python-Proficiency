print('''
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/
''')



print("Welcome to Treasure Island. Your mission is to find the treasure.")

choice_one= input("You are at a crossroad. Where do you want to go?\n    Type 'left' or 'right'\n")

if choice_one == 'left':
  choice_two = input("You have come to a lake. There is an island in the middle of the lake.\n  Type 'wait' to wait for the boat. Type 'swim to swim across.\n")
  if choice_two == 'wait':
    choice_three = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. which colour do you choose?\n")
    if choice_three == 'yellow':
      print("You Win!")
    elif choice_three == 'red':
      print("Burned by fire. Game Over.")
    elif choice_three == 'blue':
      print("Eaten by beasts. Game Over.")
    else:
      print("Game Over.")
  elif choice_two == 'swim':
    print("Attacked by trout. Game Over.")
  else:
    print("Attacked by trout. Game Over.")
elif choice_one == 'right':
  print("Fall into a hole. Game Over.")
else:
  print("Fall into a hole. Game Over.")
