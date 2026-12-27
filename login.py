import csv
from colors import *


class Login:
    def __init__(self):
        self.username = None
        self.password = None
        self.balance = 0
        self.total_balance = 0
        self.rows = []
        self.not_an_account = f"{bold}{red}Invalid username or password{reset}"

    def account(self, username, password):
        self.username = username
        self.password = password
        with open("datafile.csv") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["username"] == self.username
                    and row["password"] == self.password
                ):
                    self.balance = row["balance"]
                    self.total_balance = self.balance
                    return True
        print(self.not_an_account)
        return False

    def balance_update(self):
        with open("datafile.csv") as file1:
            reader = csv.DictReader(file1)
            for row in reader:
                if (
                    row["username"] == self.username
                    and row["password"] == self.password
                ):
                    row["balance"] = self.total_balance
                self.rows.append(row)

        with open("datafile.csv", "w") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "name",
                    "national ID",
                    "username",
                    "password",
                    "phone number",
                    "email address",
                    "balance",
                ],
            )
            writer.writeheader()
            writer.writerows(self.rows)
        self.rows = []

    def deposit(self, amount=0):
        if self.account(self.username, self.password):
            if float(amount) > 0:
                self.total_balance = float(self.balance) + float(amount)
                self.balance = self.total_balance
                return True
            else:
                print(f"{bold}{red}Please enter a valid positive number!!!{reset}")

    def withdraw(self, amount=0):
        if self.account(self.username, self.password):
            if float(amount) <= float(self.total_balance) and float(amount) > 0:
                self.total_balance = float(self.balance) - float(amount)
                self.balance = self.total_balance
                return True
            elif amount < 0:
                print(f"{bold}{red}Please enter a valid positive number!!!{reset}")
            else:
                print(f"{bold}{red}Balance is insufficient!!!{reset}")

    def transfer(self, account, amount=0):
        transfer_amount = 0
        check2 = 0
        transfer_rows = []
        field_names = []
        if float(amount) < 0:
            print(f"{bold}{red}Please enter a valid positive number!!!{reset}")
            return ""
        with open("datafile.csv") as file:
            reader = csv.DictReader(file)
            field_names = reader.fieldnames
            for row in reader:
                if row["username"] == self.username and amount <= float(row["balance"]):
                    row["balance"] = float(row["balance"]) - amount
                    self.balance = row["balance"]
                    transfer_amount = amount
                    check2 += 1
                elif row["username"] == self.username and amount > float(
                    row["balance"]
                ):
                    print("No enough money!!!")
                    return False
                transfer_rows.append(row)
            for i in range(len(transfer_rows)):
                if transfer_rows[i]["username"] == account:
                    transfer_rows[i]["balance"] = (
                        float(transfer_rows[i]["balance"]) + transfer_amount
                    )
                    check2 += 1
        if check2 == 2:
            with open("datafile.csv", "w") as file:
                writer = csv.DictWriter(file, field_names)
                writer.writeheader()
                writer.writerows(transfer_rows)
            return True
