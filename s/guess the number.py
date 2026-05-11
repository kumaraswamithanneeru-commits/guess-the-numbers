import random

def guess_the_number():
    print("--- Welcome to the Guessing Game! ---")
    print("I'm thinking of a number between 1 and 100.")
    
    # The computer picks a random number
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False

    while not guessed:
        try:
            # Take input from the user
            user_guess = int(input("Enter your guess: "))
            attempts += 1

            if user_guess < secret_number:
                print("Too low! Try again.")
            elif user_guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You found it in {attempts} attempts.")
                guessed = True
        
        except ValueError:
            print("Please enter a valid whole number.")

if __name__ == "__main__":
    guess_the_number()