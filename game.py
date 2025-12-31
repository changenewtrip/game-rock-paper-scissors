import random

options = ["rock", "paper", "scissors"]
emojis = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

player = input("choice rock, paper or scissors: ").lower()

if player not in options:
    print("valid")
else:
    computer = random.choice(options)

    print(f"your choice is: {player} {emojis[player]}")
    print(f"random choice is: {computer} {emojis[computer]}")

    if player == computer:
        print("draw")
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "scissors" and computer == "paper")
        or (player == "paper" and computer == "rock")
    ):

        print("victory !")
    else:
        print("defeat !")
