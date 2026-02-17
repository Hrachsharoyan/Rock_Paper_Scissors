import random

print("Welcome to Rock, Paper, Scissors!")

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("Type Rock/Paper/Scissors or Q to quit: ").lower()

    if user_input == "q":
        print("Goodbye!")
        break

    if user_input not in options:
        print("Invalid choice, try again.")
        continue

    computer_pick = random.choice(options)
    print("Computer picked", computer_pick + ".")

    if user_input == computer_pick:
        print("It's a tie!")

    elif (
        (user_input == "rock" and computer_pick == "scissors") or
        (user_input == "paper" and computer_pick == "rock") or
        (user_input == "scissors" and computer_pick == "paper")
    ):
        print("You Won!")
        user_wins += 1

    else:
        print("You Lost!")
        computer_wins += 1

    print("Score:")
    print("You:", user_wins)
    print("Computer:", computer_wins)
    print("----------------------")
