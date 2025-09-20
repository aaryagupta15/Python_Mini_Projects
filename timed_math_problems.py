import random
import time

operators = ['+','-','*']
mini_operand = 3
max_operand = 12
Total_problems = 10

def generate_problem():
    left_random = random.randint(mini_operand,max_operand)
    right_random = random.randint(mini_operand,max_operand)
    operator_random = random.choice(operators)

    express = str(left_random) + " " + operator_random + " " + str(right_random)
    ans = eval(express)
    return express,ans

wrong = 0
input("Press enter to start!")
print("-----------------------------------")

start_time = time.time()

for i in range(Total_problems):
    express, ans = generate_problem()
    while True:
        guess = input("Problem number " + str(i+1) + ": " + express + " = ")
        if guess == str(ans):
            print("Your answer is correct, congo!")
            break
        wrong = wrong + 1

end_time = time.time()
total_time = end_time - start_time

print("-----------------------------------")
print("Well done, you finished in: " + str(round(total_time,2)) + " seconds")