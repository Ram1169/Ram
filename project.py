import random
number=random.randint(1,30)
guess = 16

print("welcome to guess my number game!")
print("I am thinking of a number between 1 to 30.")

while guess !=number:
    guess = int(input("Enter your guess:"))

    if guess < number:
        print("Too high! Try again.")
    elif guess > number:
        print("Too less! Try again.")
    else:
        print("congratulations! you guessed the number!")
              

