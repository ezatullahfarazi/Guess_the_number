def guess_the_number():
    import random
    #Getting user's name and greeting
    user_name = input("Please enter your name: ")
    greet_msg = f"Hello, dear {user_name}!"
    
    #Generating a random number between 1 and 100
    number = random.randint(1, 100)
    print(greet_msg)
    print("I've thought of a number between 1 and 100. Try to guess it.")
    guess = None
    tries = 0
    while guess != number:
        tries += 1
        guess = int(input("Your guess: "))
        if guess < number:
            print("Too low.")
        elif guess > number:
            print("Too high.")
    print(f"Congratulations! You've guessed the number. You found the number after {tries} tries.")

if __name__ == "__main__":
    guess_the_number()