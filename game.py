import random


def main():
    print("=== Rock Paper Scissors ===")
    print("Enter your choice: rock, paper, or scissors")
    print("Type 'quit' to exit")
    print()

    wins = 0
    losses = 0
    ties = 0

    while True:
        player = input("Your choice: ").lower().strip()

        if player == "quit":
            break

        if not is_valid_choice(player):
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue

        computer = get_computer_choice()
        print(f"Computer chose: {computer}")

        result = determine_winner(player, computer)

        if result == "win":
            print("You win this round!")
            wins += 1
        elif result == "lose":
            print("Computer wins this round!")
            losses += 1
        else:
            print("It's a tie!")
            ties += 1

        print(f"Score - Wins: {wins}, Losses: {losses}, Ties: {ties}")
        print()


def is_valid_choice(choice):
    if not isinstance(choice, str):
        raise TypeError("Choice must be a string")

    valid_choices = ["rock", "paper", "scissors"]
    return choice.lower() in valid_choices


def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def determine_winner(player, computer):
    if not isinstance(player, str) or not isinstance(computer, str):
        raise TypeError("Both choices must be strings")

    player = player.lower()
    computer = computer.lower()

    if not is_valid_choice(player) or not is_valid_choice(computer):
        raise ValueError("Invalid choice provided")

    if player == computer:
        return "tie"

    winning_combinations = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

    if winning_combinations[player] == computer:
        return "win"
    else:
        return "lose"


def format_choice(choice):
    if not isinstance(choice, str):
        raise TypeError("Choice must be a string")

    return choice.capitalize()


def count_wins(results):
    if not isinstance(results, list):
        raise TypeError("Results must be a list")

    return results.count("win")


if __name__ == "__main__":
    main()
