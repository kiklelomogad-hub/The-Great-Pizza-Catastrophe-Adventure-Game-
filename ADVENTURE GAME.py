print("Welcome to The Great Pizza Catastrophe Adventure Game!")

while True:
    start = input("Are you ready to start the adventure game? (yes/no):\n").lower()

    if start == "yes":
        print("""
You are delivering a pizza to a spooky mansion.

A pale man named Steve opens the door.

Behind him you see:
- A crying werewolf
- A glowing box labeled DO NOT OPEN
- A bat-shaped pet door
""")

        print("What will you do?")
        print("1. Hand over the pizza")
        print("2. Demand a tip")
        print("3. Pet the werewolf")

        choice1 = input("Enter your choice: \n")

        if choice1 == "1":
            print("Steve smiles strangely and takes the pizza.\n")

            print("What do you do next?")
            print("1. Throw cheese")
            print("2. Apologize in Spanish")
            print("3. Do the Macarena")

            choice2 = input("Enter your choice:\n")

            if choice2 == "1":
                print("The werewolf eats the cheese and becomes your friend!")

            elif choice2 == "2":
                print("Steve is impressed and gives you a big tip!")

            elif choice2 == "3":
                print("Everyone in the mansion starts dancing!")

            else:
                print("INVALID CHOICE. TRY AGAIN")

        elif choice1 == "2":
            print("Steve offers strange items as tips.\n")

            print("1. Rubber chicken")
            print("2. Glow-in-the-dark fanny pack")
            print("3. Nephew Phil")

            choice3 = input("Enter your choice: \n")

            if choice3 == "1":
                print("The rubber chicken scares away the monsters!")

            elif choice3 == "2":
                print("You wear the glowing fanny pack and become a hero!")

            elif choice3 == "3":
                print("Nephew Phil becomes your pizza assistant!")

            else:
                print("INVALID CHOICE. TRY AGAIN")

        elif choice1 == "3":
            print("The werewolf looks at you strangely. \n")

            print("1. Pay in coupons")
            print("2. Challenge to a dance-off")
            print("3. Flee through the pet door")

            choice4 = input("Enter your choice:\n")

            if choice4 == "1":
                print("The werewolf accepts the coupons and lets you go!")

            elif choice4 == "2":
                print("You win the dance-off and the mansion applauds!")

            elif choice4 == "3":
                print("You escape safely through the pet door!")

            else:
                print("INVALID CHOICE. TRY AGAIN")

        else:
            print("INVALID CHOICE. TRY AGAIN")

    elif start == "no":
        print("Goodbye! Maybe next time.")
        break  

    else:
        print("INVALID INPUT.")

    
    restart = input("Do you want to play again? (yes/no): ").lower()
    if restart != "yes":
        print("Thanks for playing!")
        break