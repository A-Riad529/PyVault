from customer import Customer
import sys
import os

def main():
    main_screen()

def load_main_screen():
    while True:
        question1 = input("Are you a customer of this bank? :")
        os.system("clear")
        if question1.lower().strip() == "yes" or question1.lower().strip() == "y":
            user_account = authenticate_user()
            return user_account
        elif question1.lower().strip() == "no" or question1.lower().strip() == "n":
            question2 = input("Do you want to be a customer of ours? :")
            os.system("clear")
            if question2.lower().strip() == "yes" or question2.lower().strip() == "y":
                new_user = get_user()
                return new_user
            elif question2.lower().strip() == "no" or question2.lower().strip() == "n":
                sys.exit("Thanks for coming by, don't hesitate to visit in the future!!!")
        else:
            continue
    
def authenticate_user(): 
    customer = Customer(name= input("Please enter your name: "))
    while customer.name == '':
        customer.name = input("Please enter your name: ")
    os.system("clear")
    while not customer.login():
        print("Wrong username or password")
    os.system("clear")
    return customer

def get_user():
    customer = Customer(name= input("Please enter your name: "))
    while customer.name == '':
        customer.name = input("Please enter your name: ")
        os.system("clear")
    customer.sign_up()
    print("<--Sign up completed-->\n<---Please Login--->")
    while not customer.login():
        print("Wrong username or password")
    return customer

def main_screen():
    user = load_main_screen()
    while True:
        try:
            choice = int(input(
                "<----------Welcome to PyVault---------->\n<----Choose the operation you want----->\n    [1] Deposit"
                + "\n    [2] Withdraw\n    [3] Transfer\n    [4] Exit\nChoice :"
            ))
            os.system("clear")
        except ValueError:
            print("Please enter a valid number!!!")
        else:
            match choice:
                case 1:
                    print(deposit(user))
                case 2:
                    print(withdraw(user))
                case 3:
                    print(transfer(user))
                case 4:
                    sys.exit("<---Thanks for coming by, don't hesitate to revisit--->")
                case _:
                    print("Please choose a valid operation!!!!")
                    continue
        while True:
            try:
                check = checkout()
            except ValueError:
                print("Wrong choise, please give a vialid answer!!!")
            else:
                if check == 'yes':
                    break
        pass
    
def checkout():
    response = input("Do you want to preform another operation (yes/no)? :")
    os.system("clear")
    if response.lower().strip() == 'yes' or response.lower().strip() == 'y':
        return 'yes'
    elif response.lower().strip() == 'no' or response.lower().strip() == 'n':
        sys.exit("<---Thanks for coming by, don't hesitate to revisit--->")
    else:
        raise ValueError
    
def deposit(member):
    member.deposit()
    return f"You deposited ${member.amount_to_deposit} to your account successfully\n<-------------------------------------------------->\nYour current balance is ${member.balance}"

def withdraw(member):
    if member.withdraw():
        return f"You withdrew ${member.Amount_to_withdraw} from your account successfully\n<-------------------------------------------------->\nYour current balance is ${member.balance}"
    else:
        return "No enough money"

def transfer(member):
    if member.transfer():
        return f"You transferd ${member.transfer_amount} to {member.transfer_account} successfully\n<-------------------------------------------------->\nYour current balance is ${member.balance}"
    else:
        return ""

if __name__ == "__main__":
    main()