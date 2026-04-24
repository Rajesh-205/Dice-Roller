import random

def roll_dice():
    return random.randint(1,6)

def display():
    print("Welcome to Dice roller")
    input("Press ENTER to roll the Dice : ")
    print(roll_dice())

    while True:
        again_roll = input("U wanna roll the dice again (y/n):\n").lower()
        if again_roll == "y":
           print(roll_dice())
        else:
            print("Thanks for playing")
            break

display()
