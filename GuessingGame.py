"""
Program: Number Guessing Game (Menu-Driven)
Author: Tracey Smith
Date: April 10, 2026
Description:
This program is a menu-driven number guessing game written
in Python. The user selects a difficulty level (Easy, Medium,
or Hard), and the program generates a random number within
a specific range.
Easy Mode:   Guess a number between 1–10 in 3 attempts
Medium Mode: Guess a number between 1–50 in 5 attempts
Hard Mode:   Guess a number between 1–100 in 5 attempts
The program tracks the number of attempts and stores each
guess made by the user. After each incorrect guess, the
message "Try again" is displayed. If the user guesses the
correct number, "YOU WIN!" is displayed.
After the game ends (win or lose), the user is asked if they
would like to play again. The program continues until the
user chooses to exit.
"""

import random

def playGame(maxNumber, maxAttempts):
    number_to_guess = random.randint(1, maxNumber)
    attempts = 0
    guesses = []

    print(f"\nGuess a number between 1 and {maxNumber}")
    print(f"You have {maxAttempts} attempts.\n")

    while attempts < maxAttempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        guesses.append(guess)
        attempts += 1

        if guess == number_to_guess:
            print("YOU WIN!")
            print(f"You guessed it in {attempts} attempts.")
            break
        else:
            print("Try again")

    if attempts == maxAttempts and guess != number_to_guess:
        print("\nOut of attempts!")
        print(f"The correct number was: {number_to_guess}")

    print(f"Your guesses: {guesses}\n")


def main():
    while True:
        print("=== Number Guessing Game ===")
        print("1. Easy (1-10, 3 attempts)")
        print("2. Medium (1-50, 5 attempts)")
        print("3. Hard (1-100, 5 attempts)")
        print("4. Exit")

        choice = input("Select a difficulty (1-4): ")

        if choice == '1':
            playGame(10, 3)
        elif choice == '2':
            playGame(50, 5)
        elif choice == '3':
            playGame(100, 5)
        elif choice == '4':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Try again.\n")
            continue

        # Ask to play again
        again = input("Would you like to play again? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()