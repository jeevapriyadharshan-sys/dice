import random

while True:
    n = int(input("Enter number of dice: "))
    
    print("Rolling dice...")
    for i in range(n):
        dice = random.randint(1, 6)
        print(f"Dice {i+1}: {dice}")

    choice = input("Do you want to roll again? (yes/no): ").lower()
    if choice != "yes":
        print("Thank you for using Dice Roll Simulator!")
        break