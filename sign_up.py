import csv
import validators as vali
import re
class Sign_up:
    def __init__(self):
        self.name = ''
        self.national_id = ''
        self.username = ''
        self.password = ''
        self.phone_number = ''
        self.email_address = ''
        self.balance = 0
        self.users = []
        self.flag = False
        self.check = 0
    
    def create_account(self, name):
        self.name = name
        while True:
            self.users = []
            national_id = input("Enter your national ID: ")
            if self.validate_ID(national_id):
                pass
            else:
                continue
            username = input("Enter your username: ")
            if self.validate_username(username):
                pass
            else:
                continue
            password = input("Enter your password: ")
            if self.validate_password(password):
                pass
            else:
                continue
            phone_number = input("Enter your phone number with the country code(+*** ***-***-****): ")
            if self.validate_phone(phone_number):
                pass
            else:
                continue
            email_address = input("Enter your email address (optional): ")
            if self.validate_email(email_address):
                pass
            else:
                continue
            if self.check == 5:
                return True
    def validate_email(self, email):
        self.validate()
        if vali.email(email) or email == '':
            self.email_address = email
            self.check +=1
            return True
        else:
            print( "Invalid email address")
    def validate_password(self, password):
        self.validate()
        password_pattern = r'^(?=.[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[\w_]).{4,}$'
        if re.search(password_pattern, password):
            self.password = password
            self.check +=1
            return True
        else:
            print( "Invalid password")
    def validate_ID(self, ID):
        self.validate()
        id_pattern = r'^[0-9]{14}$'
        if re.search(id_pattern, ID):
            self.national_id = ID
            self.check +=1
            return True
        else:
            print( "Invalid ID number")
    def validate_phone(self, phone):
        self.validate()
        phone_pattern = r'^\+\d{1,3} \d{3}-\d{3}-\d{4}$'
        if re.search(phone_pattern, phone):
            self.phone_number = phone
            self.check +=1
            return True
        else:
            print( "Invalid phone number or invalid format")
    def validate_username(self, username):
        self.validate()
        username_pattern = r'^\w+\.*\w*$'
        if re.search(username_pattern, username) and username not in self.users:
            self.username = username
            self.check +=1
            return True
        else:
            print( "Invalid username")

    def validate(self):
        try:
            with open("datafile.csv") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.users.append(row['username'])
        except FileNotFoundError:
            with open("datafile.csv", 'w') as file:
                writer = csv.DictWriter(file, fieldnames=['name','national ID','username','password','phone number','email address','balance'])
                writer.writeheader()
        self.flag = True

    def account_adding(self):
        new_row = [self.name, self.national_id, self.username, self.password, self.phone_number, self.email_address, self.balance]
        with open("datafile.csv", 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(new_row)