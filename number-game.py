import random

# Generate a random number between 1 and 100 for the player to guess.
random_number = random.randint(1, 100)

# Keep track of how many guesses the player has made.
attempts = 0

# Display a welcome message at the start of the game.
print("🎮 Welcome to Guess the Number!")

# Keep asking for guesses until the correct number is entered.
while True:
    try:
        # Ask the player to enter a number between 1 and 100.
        user_input = int(input("Enter your guessed number between 1 and 100: "))
    except ValueError:
        # Handle invalid input such as letters or empty input.
        print("❌ Please enter a valid whole number.")
        continue

    # Increase the attempt counter after each valid guess.
    attempts += 1

    # Compare the guess with the random number and give feedback.
    if user_input > random_number:
        print("Too high!")
    elif user_input < random_number:
        print("Too low!")
    else:
        # Congratulate the player when the correct number is guessed.
        print("Correct! You guessed the number in", attempts, "attempts.")
        break