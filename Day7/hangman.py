import random

word_list = ["python", "hangman", "challenge", "keyboard", "elephant", "mystery", "discover", "rainbow", "butterfly", "adventure"]

hangman_stages = [
"""
    +---+
    |   |
    O   |
   /|\  |
   / \  |
            |
=========
""",
"""
    +---+
    |   |
    O   |
   /|\  |
   /    |
            |
=========
""",
"""
    +---+
    |   |
    O   |
   /|\  |
            |
            |
=========
""",
"""
    +---+
    |   |
    O   |
   /|   |
            |
            |
=========
""",
"""
    +---+
    |   |
    O   |
    |   |
            |
            |
=========
""",
"""
    +---+
    |   |
    O   |
            |
            |
            |
=========
""",
"""
    +---+
    |   |
            |
            |
            |
            |
=========
""",
]

lives = 6

word = random.choice(word_list)

placeholder = ""

for position in range(0, len(word)):
    placeholder += "_"

print("Word to guess" + placeholder)


game_over = False

correct_letters = []

while not game_over:

    print(f"Lives left before you lose:{lives}")
    guess = input("Guess a letter: ").lower()

    if guess in correct_letters: 
        print("You have already guessed this letter!")

    display = ""
  
    for letter in word:
        if guess == letter:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
            correct_letters.append(letter)

    print(display)

    if guess not in word:
        lives -= 1
        if lives == 0:
            game_over = True
            print("You Lose!")


    if "_" not in display:
        game_over = True
        print("You win.")

    print(hangman_stages[lives])
