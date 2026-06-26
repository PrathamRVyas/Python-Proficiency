#functions with 1 parameter

def greet(name):
    print(f"Hey {name}!")
    print("How are")
    print("You!")

# greet("Pratham")

#functions with multiple parameters

def greet_with(name,location):
    print(f"Hey {name}, from {location}!")


greet_with("Pratham","Vadodara") #Positional Arguments

greet_with(location = "Vadodara",name = "Pratham") #Keyword Arguments (Feature not in C++, Java, JS)

