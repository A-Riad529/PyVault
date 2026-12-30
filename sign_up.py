import csv
import validators as vali
import re
from colors import *


class Sign_up:
    def __init__(self):
        self.name = ""
        self.national_id = ""
        self.username = ""
        self.password = ""
        self.phone_number = ""
        self.email_address = ""
        self.balance = 0
        self.users = []
        self.emails = []
        self.phones = []
        self.IDs = []
        self.flag = False
        self.check = 0

    def create_account(self, name):
        self.name = name
        while True:
            self.check = 0
            self.users = []
            self.phones = []
            self.emails = []
            self.IDs = []
            national_id = input(f"{bold}{dark_gold}Enter your national ID: {reset}")
            if self.validate_ID(national_id):
                pass
            else:
                continue
            username = input(f"{bold}{dark_gold}Enter your username: {reset}")
            if self.validate_username(username):
                pass
            else:
                continue
            password = input(f"{bold}{dark_gold}Enter your password: {reset}")
            if self.validate_password(password):
                pass
            else:
                continue
            phone_number = input(
                f"{bold}{dark_gold}Enter your phone number with the country code(+*** ***-***-****): {reset}"
            )
            if self.validate_phone(phone_number):
                pass
            else:
                continue
            email_address = input(
                f"{bold}{dark_gold}Enter your email address (optional): {reset}"
            )
            if self.validate_email(email_address):
                pass
            else:
                continue
            if self.check == 5:
                return True

    def validate_email(self, email):
        self.validate()
        if vali.email(email) or email == "":
            if email in self.emails:
                print(f"{bold}{red}Invalid, email is already registered!!{reset}")
                return False
            self.email_address = email
            self.check += 1
            return True
        else:
            print(f"{bold}{red}Invalid email address{reset}")

    def validate_password(self, password):
        self.validate()
        password_pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[\w_]).{4,}$"
        if re.search(password_pattern, password):
            self.password = password
            self.check += 1
            return True
        else:
            print(f"{red}Invalid password{reset}")

    def validate_ID(self, ID):
        self.validate()
        id_pattern = r"^[0-9]{14}$"
        if re.search(id_pattern, ID):
            if ID in self.IDs:
                print(f"{bold}{red}Invalid, ID is already registered!!{reset}")
                return False
            self.national_id = ID
            self.check += 1
            return True
        else:
            print(f"{bold}{red}Invalid ID number{reset}")

    def validate_phone(self, phone):
        self.validate()
        phone_pattern = r"^\+\d{1,3} \d{3}-\d{3}-\d{4}$"
        if re.search(phone_pattern, phone):
            if phone in self.phones:
                print(f"{bold}{red}Invalid, phone number is already registered!!{reset}")
                return False
            self.phone_number = phone
            self.check += 1
            return True
        else:
            print(f"{bold}{red}Invalid phone number or invalid format{reset}")

    def validate_username(self, username):
        self.validate()
        username_pattern = r"^\w+\.*\w*$"
        if re.search(username_pattern, username):
            if username in self.users:
                print(f"{bold}{red}Invalid, username is already taken!!!{reset}")
                return False
            self.username = username
            self.check += 1
            return True
        else:
            print(f"{bold}{red}Invalid username{reset}")

    def validate(self):
        try:
            with open("datafile.csv") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.users.append(row["username"])
                    self.phones.append(row["phone number"])
                    self.emails.append(row["email address"])
                    self.IDs.append(row["national ID"])
        except FileNotFoundError:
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
        self.flag = True

    def account_adding(self):
        new_row = [
            self.name.lower().strip(),
            self.national_id,
            self.username,
            self.password,
            self.phone_number,
            self.email_address,
            self.balance,
        ]
        with open("datafile.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(new_row)
