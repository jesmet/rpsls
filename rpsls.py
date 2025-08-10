import random

choices = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️",
    "lizard": "🦎",
    "spock": "🖖"
}

rules = {
    "rock": ["scissors", "lizard"],
    "paper": ["rock", "spock"],
    "scissors": ["paper", "lizard"],
    "lizard": ["spock", "paper"],
    "spock": ["scissors", "rock"]
}

def get_player_choice():
    print("\nChoose one:")
    for choice, emoji in choices.items():
        print(f" - {choice.capitalize()} {emoji}")
    while True:
        player = input("Your choice: ").strip().lower()
        if player in choices:
            return player
        print("❌ Invalid choice! Try again.")

def get_computer_choice():
    return random.choice(list(choices.keys()))

def decide_winner(player, computer):
    if player == computer:
        return "draw"
    elif computer in rules[player]:
        return "player"
    else:
        return "computer"

def play_game():
    print("=== Rock Paper Scissors Lizard Spock ===")
    score = {"player": 0, "computer": 0, "draw": 0}

    while True:
        player = get_player_choice()
        computer = get_computer_choice()

        print(f"\nYou chose: {choices[player]} {player.capitalize()}")
        print(f"Computer chose: {choices[computer]} {computer.capitalize()}")

        winner = decide_winner(player, computer)
        if winner == "draw":
            print("🤝 It's a draw!")
        elif winner == "player":
            print("🎉 You win!")
        else:
            print("💻 Computer wins!")

        score[winner] += 1
        print(f"Score → You: {score['player']} | Computer: {score['computer']} | Draws: {score['draw']}")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nFinal score:")
            print(f"You: {score['player']} | Computer: {score['computer']} | Draws: {score['draw']}")
            print("Thanks for playing! 👋")
            break

if __name__ == "__main__":
    play_game()
