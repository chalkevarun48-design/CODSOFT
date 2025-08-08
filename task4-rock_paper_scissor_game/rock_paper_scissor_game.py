import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_user_choice():
    choice = input("Enter rock, paper, or scissors: ").strip().lower()
    if choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        return None
    return choice

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def play():
    print("--- Rock Paper Scissors ---")
    while True:
        user = get_user_choice()
        if user is None:
            continue

        computer = get_computer_choice()
        print(f"Computer chose: {computer}")
        print(determine_winner(user, computer))

        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play()
