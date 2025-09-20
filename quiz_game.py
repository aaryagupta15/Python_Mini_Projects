print("Welcome to the Quiz!!!")
ready = input("Do you want to play? ")
print(ready)

if(ready.lower() != "yes"):
    quit()

print("Okay, let's play: ")
point = 0

ans = input("What does CPU stand for? ")
if ans.lower() == "central processing unit":
    print("Correct!")
    point = point + 1
else:
    print("Incorrect!")

ans = input("What does GUI stand for? ")
if ans.lower() == "graphical user interface":
    print("Correct!")
    point = point + 1
else:
    print("Incorrect!")

ans = input("Is mouse an input part? ")
if ans.lower() == "yes":
    print("Correct!")
    point = point + 1
else:
    print("Incorrect!")

ans = input("Which company owns Iphone? ")
if ans.lower() == "apple":
    print("Correct!")
    point = point + 1
else:
    print("Incorrect!")

ans = input("Which company owns Galaxy S9 ")
if ans.lower() == "samsung":
    print("Correct!")
    point = point + 1
else:
    print("Incorrect!")

print(f''' Well Done! Your questions are complete
      Here is your score: {point}/5
      And your percentage is {point/5*100} ''')
    


