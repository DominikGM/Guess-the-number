import random

play = "y"
while play == "y":
    print("====== Guess the number ======")
    print("Select a number from 1 to 100")
    print("You have only 10 trials")


    number = None
    trials = 0
    secret = random.randint(1, 100)

    while number != secret:
        user_input= input()

        if not user_input.isdigit():
         print("Use only numbers")
         continue

        number = int(user_input)
        trials += 1
        print(f"Pozostało prób: {10 - trials}")

        if trials == 10 and number != secret:
            print("You lose")
            break
            
        elif secret > number:
            print("Higher")

        elif secret < number:
            print("Lower")
        
        else:
            print(f"You guessed on the {trials} try")
    play = input("Play again? (y/n): ")