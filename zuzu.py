import random
while True:
    print("\nMenu:")
    print("1. Play Rock-Paper-Scissors")
    print("2. Play Guess the Number")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")
    
    if choice == '1':
        # Rock-Paper-Scissors game
        print("\nRock-Paper-Scissors Game!")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        user = int(input("Enter your choice (1-3): "))
        computer = random.randint(1, 3)
        print(f"Computer chose: {computer}")
        if user == computer:
            print("It's a tie!")
        elif (user == 1 and computer == 3) or \
             (user == 2 and computer == 1) or \
             (user == 3 and computer == 2):
            print("You win!")
        else:
            print("Computer wins!")
    
    elif choice == '2':
        # Guess the Number game
        number_to_guess = random.randint(1, 10)
        attempts = 0
        while True:
            guess = int(input("Guess a number between 1 and 10: "))
            if guess < 1 or guess > 10:
                print("Please guess a number within the range of 1 to 10.")
                continue
            attempts += 1
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
                break
    
    elif choice == '3':
        print("Exiting the game. Goodbye!")
        break
    
    else:
        print("Invalid choice! Please select a valid option.")
