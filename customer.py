from login import Login
from sign_up import Sign_up
import colors as co


class Customer:
    def __init__(self, name="", Id="", username="", phone_number="", balance=0):
        self.name = name
        self.Id = Id
        self._username = username
        self.phone_number = phone_number
        self._balance = balance
        self.account = Login()
        self.new_account = Sign_up()
        # self.transfer_amount = 0

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            print(f"{co.bold}{co.red}Missing name!!!{co.reset}")
        self._name = name

    @property
    def username(self):
        return self._username

    @property
    def balance(self):
        return self.account.balance

    def login(self):
        if self.account.account(
            input(f"{co.bold}{co.dark_gold}Enter the username: {co.reset}"),
            input(f"{co.bold}{co.dark_gold}Enter the Password: {co.reset}"),
        ):
            return True

    def deposit(self):
        try:
            self.amount_to_deposit = float(
                input(f"{co.bold}{co.dark_gold}Amount to deposit: {co.reset}")
            )
        except ValueError:
            print(f"{co.bold}{co.red}Please enter a positive number!!{co.reset}")
            return False
        else:
            if self.account.deposit(self.amount_to_deposit):
                self.account.balance_update()
                return True

    def withdraw(self):
        try:
            self.Amount_to_withdraw = float(
                input(f"{co.bold}{co.dark_gold}Amount to withdraw: {co.reset}")
            )
        except ValueError:
            print(f"{co.bold}{co.red}Please enter a positive number!!{co.reset}")
            return False
        else:
            if self.account.withdraw(self.Amount_to_withdraw):
                self.account.balance_update()
                return True

    def transfer(self):
        self.transfer_account = input(
            f"{co.bold}{co.dark_gold}Who do you want to transfer to (username): {co.reset}"
        )
        while True:
            try:
                self.transfer_amount = float(
                    input(
                        f"{co.bold}{co.dark_gold}Enter the amount to transfer: {co.reset}"
                    )
                )
            except ValueError:
                print(f"{co.bold}{co.red}Please enter a positive number!!!{co.reset}")
            else:
                break
        if self.account.transfer(self.transfer_account, self.transfer_amount):
            return True
        else:
            return False

    def sign_up(self):
        if self.new_account.create_account(self.name):
            self.new_account.account_adding()
            return True
