import random

coins = 100

while True:
    print()
    print("💰 Coins:", coins)
    print("1. 🎲 Roll")
    print("2. 🚪 Quit")

    choice = input("Choose: ")

    if choice == "1":
        roll = random.randint(1, 1000)
        print("🎲 You rolled:", roll)

        if roll == 1000:
            print("🌟 LEGENDARY! (1 in 1000)")
            coins += 100
        elif roll >= 990:
            print("💎 SUPER RARE!")
            coins += 50
        elif roll >= 950:
            print("🔥 VERY RARE!")
            coins += 20
        elif roll >= 900:
            print("⭐ RARE!")
            coins += 10
        else:
            print("🙂 Common")
            coins += 1

    elif choice == "2":
        print("Goodbye!")
        break

    else:
        print("❌ Invalid choice!")
