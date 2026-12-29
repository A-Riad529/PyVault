from customer import Customer
import sys
import csv
import os
from colors import *


def main():
    main_screen()


def load_main_screen():
    names = []
    while True:
        question1 = input(f"{bold}{dark_gold}Are you a customer of this bank? :{reset}")
        os.system("clear")
        if question1.lower().strip() == "yes" or question1.lower().strip() == "y":
            with open("datafile.csv") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    names.append(row["name"])
            if len(names) == 0:
                print(f"{bold}{red}There is no current customers!!!\nPlease sign up{reset}")
                continue
            user_account = authenticate_user()
            return user_account
        elif question1.lower().strip() == "no" or question1.lower().strip() == "n":
            question2 = input(
                f"{bold}{dark_gold}Do you want to be a customer of ours? :{reset}"
            )
            os.system("clear")
            if question2.lower().strip() == "yes" or question2.lower().strip() == "y":
                new_user = get_user()
                return new_user
            elif question2.lower().strip() == "no" or question2.lower().strip() == "n":
                sys.exit(
                    f"{bold}{dark_gold}Thanks for coming by, don't hesitate to visit in the future!!!{reset}"
                )
        else:
            continue


def authenticate_user():
    customer = Customer(name=input(f"{bold}{dark_gold}Please enter your name: {reset}"))
    while customer.name == "":
        customer.name = input(f"{bold}{dark_gold}Please enter your name: {reset}")
    with open("datafile.csv") as file:
        names = [""]
        reader = csv.DictReader(file)
        for row in reader:
            names.append(row["name"].strip().lower())
        while customer.name.strip().lower() not in names:
            print(f"{bold}{red}Name doesn't exist!!{reset}")
            customer.name = input(f"{bold}{dark_gold}Please enter your name: {reset}")
    while not customer.login():
        print(f"{bold}{red}Wrong username or password{reset}")
    os.system("clear")
    return customer


def get_user():
    customer = Customer(name=input(f"{bold}{dark_gold}Please enter your name: {reset}"))
    while customer.name == "":
        customer.name = input(f"{bold}{dark_gold}Please enter your name: {reset}")
        os.system("clear")
    customer.sign_up()
    print(
        f"{bold}{green}<--Sign up completed-->{reset}\n{yellow}<---Please Login--->{reset}"
    )
    while not customer.login():
        print(f"{bold}{red}Wrong username or password{reset}")
    return customer


def main_screen():
    user = load_main_screen()
    while True:
        try:
            choice = int(
                input(
                    f"{bold}{gold}<----------Welcome to PyVault---------->{reset}\n{gold}<----Choose the operation you want----->{reset}\n    {bold}[1]{reset} {purple_basic}Deposit{reset}"
                    + f"\n    {bold}[2]{reset} {purple_basic}Withdraw{reset}\n    {bold}[3]{reset} {purple_basic}Transfer{reset}\n    {bold}[4]{reset} {purple_basic}Show Balance{reset}\n    {bold}[5]{reset} {purple_basic}Exit{reset}\n{yellow}Choice :{reset}"
                )
            )
        except ValueError:
            print(f"{bold}{red}Please enter a valid number!!!{reset}")
        else:
            match choice:
                case 1:
                    os.system("clear")
                    print(deposit(user))
                case 2:
                    os.system("clear")
                    print(withdraw(user))
                case 3:
                    os.system("clear")
                    print(transfer(user))
                case 4:
                    print(
                        f"{bold}{blue}Your current balance is {reset}{green}${user.balance}{reset}"
                    )
                case 5:
                    sys.exit(
                        f"{royal_purple}<---Thanks for coming by, don't hesitate to revisit--->{reset}"
                    )
                case _:
                    print(f"{bold}{red}Please choose a valid operation!!!!{reset}")
                    continue
        while True:
            try:
                check = checkout()
            except ValueError:
                print(f"{bold}{red}Wrong choice, please give a valid answer!!!{reset}")
            else:
                if check == "yes":
                    break
        pass


def checkout():
    response = input(
        f"{bold}{dark_gold}Do you want to perform another operation (yes/no)? :{reset}"
    )
    if response.lower().strip() == "yes" or response.lower().strip() == "y":
        os.system("clear")
        return "yes"
    elif response.lower().strip() == "no" or response.lower().strip() == "n":
        sys.exit(
            f"{royal_purple}<---Thanks for coming by, don't hesitate to revisit--->{reset}"
        )
    else:
        raise ValueError


def deposit(member):
    if member.deposit():
        return f"{bold}{blue}You deposited{reset}{green} ${member.amount_to_deposit}{reset} {bold}{blue}to your account successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset} {green}${member.balance}{reset}"
    else:
        return ""


def withdraw(member):
    if member.withdraw():
        return f"{bold}{blue}You withdrew{reset}{green} ${member.Amount_to_withdraw}{reset} {bold}{blue}from your account successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset}{green} ${member.balance}{reset}"
    else:
        return ""


def transfer(member):
    if member.transfer():
        return f"{bold}{blue}You transferred{reset}{green} ${member.transfer_amount}{reset}{bold}{blue} to {reset}{purple}{member.transfer_account}{reset} {bold}{blue}successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset}{green} ${member.balance}{reset}"
    else:
        return ""


if __name__ == "__main__":
    main()
