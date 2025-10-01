import random
import time
import os

def clear_screen():
    # Cleare the console screen 
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    # Display the game Banner 
    print("_" * 40)
    print("Number Guessing Game")
    print("_" * 40)
    print()

def show_loading(message="Selecting a number"):
    #  Simalters Lodaing Animation 
    print(message, end="", flush=True)
    for _ in range(3):
        time.sleep(0.4)
        print(".", end="", flush=True)
    print("\n")

def get_user_guess():
    # User for a volid interger guess 
    while True:
        try:
            return int(input("Enter your guess (1-100): "))
        except ValueError:
            print("Invalid input. Please enter a number.")

def play_game():
    # Run the number guessing game logic 
    clear_screen()
    print_banner()
    print("I am thinking of a number between 1 and 100.")
    show_loading()

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = get_user_guess()
        attempts += 1

        if guess < secret_number:
            print("Too low. Try again.\n")
        elif guess > secret_number:
            print("Too high. Try again.\n")
        else:
            print(f"\nCongratulations! You guessed the number {secret_number} in {attempts} attempts.")
            break

def main():
    # Main Loop for the game with reply option 
    while True:
        play_game()
        replay = input("\nDo you want to play again? (y/n): ").strip().lower()
        if replay != 'y':
            print("\nThank you for playing. Goodbye!")
            break
        clear_screen()

if __name__ == "__main__":
    main()
    
# Program End
