import random

def get_number(prompt_text):
    """Ask the user for a number multiple times until valid input."""
    while True:
        print(f"{prompt_text} (try an integer between 1 and 100)")
        try:
            number = int(input("> "))
            if 1 <= number <= 100:
                return number
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input! Please enter an integer.")

def main():
    """Run the game."""
    # Create a random secret number
    secret = random.randint(1, 100)
    print("=" * 30)
    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")
    print("You have 5 tries to guess it.")
    print("=" * 30)
    print()
    # Ask for the secret number
    secret = get_number(f"What's your guess? (guess {secret})")
    attempts = 0
    max_attempts = 5
    print(f"\nSecret number: {secret}")
    while attempts < max_attempts and secret != guessed:
        user_guess = get_number("Your guess? ")
        attempts += 1
    if secret == guessed:
        print(f"\n{'=' * 30}")
        print("🎉 Congratulations! You guessed it!")
        print(f"{'=' * 30}")
        print(f"You won in {attempts} attempt(s).")
        print(f"The number was actually: {secret}")
    else:
        print(f"\n{'=' * 30}")
        print("😞 Game over! That wasn't right.")
        print(f"{'=' * 30}")
        print(f"You needed {attempts} attempts and got to {attempts}.")
        print(f"The number was actually: {secret}")
        
def difficulty_mode():
    """Ask user for game difficulty level."""
    while True:
        print("\nChoose a difficulty:")
        print("1. Easy (target 1-20)")
        print("2. Hard (target 81-100)")
        choice = input("> ").strip()
        if choice in ["1", "2"]:
            if choice == "1":
                secret = random.randint(1, 20)
                return secret
            elif choice == "2":
                secret = random.randint(81, 100)
                return secret
            else:
                print("Please enter '1' for easy or '2' for hard.")
        else:
            print("Invalid choice. Enter 1 or 2.")
def main_game():
    """Main game loop."""
    try:
        while True:
            difficulty = difficulty_mode()
            secret = random.randint(1, 100)
            attempts = 0
            print(f"Secret number: {secret}")
            print("-" * 30)
            user_guess = get_number("Your guess? ")
            attempts += 1
            if secret == user_guess:
                print(f"\nYou won in {attempts} try(s)! 🎉")
            else:
                attempts += 1
                print(f"Correct answer was: {secret}. You needed {attempts} tries.")
    except KeyboardInterrupt:
        print("\n\nGame cancelled. Thanks for playing!")
        return

if __name__ == "__main__":
    # Ask if user wants to play again immediately or start over
    import sys
    try:
        choice = input("Play now and reset the game? (y/n) ").strip().lower()
        if choice in ["y", "yes"]:
            main_game()
    except EOFError:
        print("\n\nGame cancelled. Thanks for playing!")