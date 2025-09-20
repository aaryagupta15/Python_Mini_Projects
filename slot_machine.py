import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

def deposit():
    while True:
        amount = input("What would you like to deposit? ")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount should be greater than 0.")
        else:
            print("Please enter a number: ")
    return amount

def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines you want to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1<= lines <=3:
                break
            else:
                print("Enter the valid number of lines.")
        else:
            print("Please enter a number: ")
    return lines

def get_bet():
    while True:
        bet = input("What would you bet on each line? ")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                break
            else:
                print(f"Enter valid amount between {MIN_BET} & {MAX_BET}.")
        else:
            print("Please enter a number: ")
    return bet

def main():
    balance = deposit()
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = lines * bet
        if total_bet>= balance:
            print(f"You do not have enough balance to bet on. Your current balance is {balance}.")
        else:
            break

    print(f"You are betting {bet} on {lines} lines. Total bet is equal to: {total_bet}")

main()