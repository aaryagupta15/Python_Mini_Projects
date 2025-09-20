import random


pointer = 0
start = int(input("Type a number: "))

if start <= 0:
        print("Oh!, please type number larger than 0")
        quit()

else:
    while True:
        pointer = pointer + 1
        guess = int(input("Guess a number: "))
        random_ans = int(random.randrange(start))
        print(random_ans)
        if random_ans == guess:
            print(f"You won in {pointer} guess(es)!!!")
            break
        else:
            continue