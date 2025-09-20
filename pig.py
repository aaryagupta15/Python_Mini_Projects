import random

def roll():
    min_value = 1 
    max_value = 6
    random_number = random.randint(min_value, max_value)
    return random_number

while True:
    players = input("Enter the number of players from 2 - 4: ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <=4 :
            break
        else:
            print("Enter a number between 2 and 4")
    else:
        print("Enter a valid number")

max_score = 50
player_scores = [0 for _ in range(players)]
winner = 0

while max(player_scores) < max_score:
    for index in range(players):
        print("Turn for ", index+1, " has started")
        print("Your total score is: ", player_scores[index], "\n")
        current_score = 0
        
        while True:
            ans = input("Would you like to roll (y)? ").lower()
            if ans != "y":
                break

            value = roll()
            if value == 1:
                print("Oops!, you rolled a 1, your turn ended for now")
                current_score = 0
                break
            else:
                current_score = current_score + value
                print("You rolled a ", value)
            
            print("Your current score is: ", current_score)
            if current_score > max_score:
                    winner = index+1
                    break
        
        player_scores[index] = player_scores[index] + current_score
        print("Your total score is: ", player_scores[index], "\n")


print("Winner is player number ", winner)
    
                
                





