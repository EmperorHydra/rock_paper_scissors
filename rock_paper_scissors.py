import random
print("Rock, Paper, Scissors Game!")
player_choice = input("Choose rock,paper, or scissors: ").lower()
computer_choice = random.choice(["rock","paper", "scissors"])
if (player_choice == "rock" and computer_choice == "scissors") or (player_choice == "paper" and computer_choice == "rock") or (player_choice == "scissors" and computer_choice == "paper"):
    winner = "Player"
elif player_choice == computer_choice:
    winner = "Tie"
else:
    winner = "Computer"

if winner == "Player":
    print("You win!")
elif winner == "Computer":
    print("Computer wins!")
else:
    print("It's a tie!")