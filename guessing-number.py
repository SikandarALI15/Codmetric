import random

def number_guessing_game():
    print("=== Welcome to the Number Guessing Game! ===")
    print("I have selected a random number between 1 and 100. Try to guess it!")
    
    # Requirement 1: Generate a random number using Python's random.randint() function
    secret_number = random.randint(1, 100)
    
    # Requirement 3: Keep track of attempts using a counter variable
    attempts = 0
    
    while True:
        user_input = input("\nEnter your guess: ")
        
        # Requirement 4: Validate user input with input validation to ensure proper integer input
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue  # Skips the rest of the loop and asks for input again without counting the attempt
            
        # Increment the attempt counter after a valid integer input
        attempts += 1
        
        # Requirement 2: Use if-elif-else statements to provide feedback
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"\n🎉 Congratulations! You guessed the correct number!")
            # Displaying the total attempts at the end
            print(f"Total attempts: {attempts}")
            break

if __name__ == "__main__":
    number_guessing_game()