import random
import webbrowser

while True:
    print("🎮 Guess the Number Game!")
    print("I'm thinking of a number between 1 and 100")
    print("⚠️ Don't type 'rick roll'!")

    secret = random.randint(1, 100)

    while True:
        guess = input("Your guess: ")

        if guess.lower() == "rick roll":
            print("😈 I told you not to say rick roll!")
            webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
            continue

        if not guess.isdigit():
            print("❌ Please type a number!")
            continue

        guess = int(guess)

        if guess == secret:
            print("🎉 Correct! You win!")
            print("🧠 GALAXY BRAIN!")
            webbrowser.open("https://knowyourmeme.com/memes/galaxy-brain")
            break

        elif guess < secret:
            print("📈 Too low!")

        else:
            print("📉 Too high!")

    again = input("Type 'again' to play again: ").lower()

    if again != "again":
        print("👋 Goodbye!")
        break
