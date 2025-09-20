import random

user_wins = 0
computer_wins = 0
point = 0

while True:

    user_input = input("Type Rock/Paper/Scissors or Q to quit ").lower()
    if user_input == "q":
        break

    if user_input not in ["rock","paper","scissors"]:
        continue

    random_number = random.randint(0,2)  
    # rock = 0, paper = 1, scissors = 2
    if random_number == 0:
        print("Computer's guess: rock ")
    elif random_number == 1:
        print("Computer's guess: paper")
    else:
        print("Computer's guess: scissors")

    if user_input == "rock":
        if random_number == 2:
            point = point + 1
            print("You won, points = ",point)       
        elif random_number == 0:
            print("No points")
            continue 
        else:
            print("You lost")
            continue
        
    if user_input == "scissors":
        if random_number == 1:
            point = point + 1
            print("You won, points = ",point)    
        elif random_number == 2:
            print("No points")
            continue     
        else:
            print("You lost")
            continue

    if user_input == "paper":
        if random_number == 0:
            point = point + 1
            print("You won, points = ",point)    
        elif random_number == 1:
            print("No points")
            continue     
        else:
            print("You lost")
            continue

print("Thanks for playing!!!, you won " + str(point) + " points.")




