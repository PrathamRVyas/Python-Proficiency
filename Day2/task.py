#Subscripting
print("Hello"[-1])

#Strings
print("123" + "456")

#Integer = Whole number
print(123 + 456)

#Large Integers
print(123_456_789)

#Float
print(3.14159)

#Boolean
print(True)
print(False)

#type function
print(type("Hello"))
print(type(123))
print(type(12.3))
print(type(True))

#type conversion - int() float() str() bool()
print(type(int("123")))
print(int("123") + int("456"))

#int("abc") #Value error

print("Number of letters in your name: " + str(len(input("Enter your name"))))

#operators

print(7-2)
print(3*2)
print(6/3)
print(6//3)
print(2**3)

print(3 * (3 + 3) / 3 - 3)

# Round function to round up
print(round(30.85392589))

print(round(30.764832,2)) # round till 2 decimal numbers

#assignment operators
score = 0

score += 1

print(score)

#f-strings
print(f"Your score is {score}")