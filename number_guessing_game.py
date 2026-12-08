import random

# Python picks a secret number between 1 and 20
your_number = random.randint(1, 20)

# Ask the player to guess a number
# input() gives us text, so int() turns it into a whole number
guess = int(input("Guess a number between 1 and 20: "))

# Check the guess
if guess == your_number:
    print("You got it!")
elif guess < your_number:
    print("Too low, try again!")
else:
    print("Too high, try again!")
