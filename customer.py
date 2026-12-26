from login import Login
from sign_up import Sign_up
class Customer:
    def __init__(self, name = '', Id = '', username = '', phone_number = '', balance = 0):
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
            print("Missing name")
        self._name = name
    
    @property
    def username(self):
        return self._username
    
    @property
    def balance(self):
        return self.account.balance
    
    def login(self):
        if self.account.account(input("Enter the username: "), input("Enter the Password: ")):
            return True
        
    def deposit(self):
        self.amount_to_deposit = input("Amount to deposit: ")
        if self.account.deposit(self.amount_to_deposit):
            self.account.balance_update()
            
    def withdraw(self):
        self.Amount_to_withdraw = input("Amount to withdraw: ")
        if self.account.withdraw(self.Amount_to_withdraw):
            self.account.balance_update()
            return True
        else:
            return False

    def transfer(self):
        self.transfer_account = input("Who do you want to transfer to (username): ")
        while True:
            try:
                self.transfer_amount = float(input("Enter the amount to transfer: "))
            except ValueError:
                print("This is not a number!!!\n Please enter a valid number!!")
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