import random

choices = ['rock', 'paper', 'scissors']

user_score = 0
computer_score = 0

def show_scores():
    print(f"\nCurrent Scores:")
    print(f"🧑 You: {user_score}")
    print(f"💻 Computer: {computer_score}")

def decide_winner(user, computer):
    global user_score, computer_score
    if user == computer:
        print("🤝 It's a tie!")
    elif (
        (user == 'rock' and computer == 'scissors') or
        (user == 'scissors' and computer == 'paper') or
        (user == 'paper' and computer == 'rock')
    ):
        print("🎉 You win!")
        user_score += 1
    else:
        print("💻 Computer wins!")
        computer_score += 1

print("🎮 Welcome to Rock-Paper-Scissors Game!")
while True:
    print("\nChoose one: rock 🪨 / paper 📄 / scissors ✂️")
    user_choice = input("Your choice: ").lower()

    if user_choice not in choices:
        print("⚠️ Invalid choice. Please try again.")
        continue

    computer_choice = random.choice(choices)

    print(f"\n🧑 You chose: {user_choice}")
    print(f"💻 Computer chose: {computer_choice}")

    decide_winner(user_choice, computer_choice)
    show_scores()

    again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if again != 'yes':
        print("\n🏁 Game Over!")
        show_scores()
        print("Thanks for playing! 👋")
        break
