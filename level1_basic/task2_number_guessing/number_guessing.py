"""
Level 1 - Task 2: Number Guessing Game
----------------------------------------
The program randomly generates a number between 1 and 100.
The user has up to MAX_ATTEMPTS guesses and receives
"Too high" / "Too low" feedback after each wrong guess.
"""

import random  # Used to generate a random secret number

MAX_ATTEMPTS = 7  # Maximum number of guesses the user is allowed


def play_game():
    """Run one round of the guessing game."""

    # Generate a random secret number between 1 and 100 (inclusive)
    secret = random.randint(1, 100)
    attempts_left = MAX_ATTEMPTS

    print("\n===== Number Guessing Game =====")
    print(f"I have picked a number between 1 and 100.")
    print(f"You have {MAX_ATTEMPTS} attempts to guess it.\n")

    while attempts_left > 0:
        # Show remaining attempts so the user can plan their guesses
        print(f"Attempts remaining: {attempts_left}")

        # Get the user's guess
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.\n")
            continue  # Don't count invalid input as an attempt

        attempts_left -= 1

        # Compare the guess to the secret number
        if guess == secret:
            print(f"\n🎉 Correct! The number was {secret}.")
            print(f"You guessed it in {MAX_ATTEMPTS - attempts_left} attempt(s)!")
            return  # Exit the function — game won

        elif guess < secret:
            print("Too low! Try a higher number.\n")
        else:
            print("Too high! Try a lower number.\n")

    # The user ran out of attempts
    print(f"\n❌ Out of attempts! The secret number was {secret}.")


def main():
    """Outer loop: let the user play multiple rounds."""
    while True:
        play_game()

        again = input("\nPlay again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
