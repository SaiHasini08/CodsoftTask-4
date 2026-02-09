user_score = 0
computer_score = 0
count = 0

while True:
    print("\n--- ROCK PAPER SCISSORS GAME ---")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("Enter your choice (1/2/3): ")

    if user_choice == "1":
        user = "rock"
    elif user_choice == "2":
        user = "paper"
    elif user_choice == "3":
        user = "scissors"
    else:
        print("Invalid choice! Try again.")
        continue

    if count % 3 == 0:
        computer = "rock"
    elif count % 3 == 1:
        computer = "paper"
    else:
        computer = "scissors"

    count = count + 1

    print("You chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("Result: It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print("Result: You win!")
        user_score = user_score + 1
    else:
        print("Result: Computer wins!")
        computer_score = computer_score + 1

    print("Score -> You:", user_score, "| Computer:", computer_score)

    again = input("Do you want to play again? (yes/no): ")
    if again != "yes":
        print("\nGame Over!")
        print("Final Score -> You:", user_score, "| Computer:", computer_score)
        break
