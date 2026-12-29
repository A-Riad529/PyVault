# PyVault
#### Video Demo:  <https://youtu.be/rCVq5xHexQ0?si=35QhshHWOSdvpjbK>
#### Description:

PyVault is a simple bank program written in Python that runs in the terminal. It lets users create a new bank account, log in to an existing account, deposit money, withdraw money, transfer money to another user, and check their balance. All user accounts and balances are saved locally in a CSV file called `datafile.csv`.

When you run the program, it first asks if you are already a customer. If you answer `yes`, you can enter your name, username, and password to log in. If you answer `no`, it asks if you want to become a customer and guides you through creating a new account. After logging in, you see a colored menu with five choices: deposit, withdraw, transfer, show balance, and exit. After each action, the program asks if you want to do something else or quit.

## What You Can Do

- **Create an account**: Sign up with your name, national ID, username, password, phone number, and an optional email address. New accounts start with a balance of `0`.
- **Log in**: Enter your username and password to access your account.
- **Deposit money**: Add any positive amount to your balance.
- **Withdraw money**: Take out a positive amount as long as you have enough money in your account.
- **Transfer money**: Send money to another registered user by typing their username. Both accounts are updated automatically in `datafile.csv`.
- **Show balance**: See how much money is currently in your account.

## Project Files

- `project.py`: The main file you run to start the program. It handles the welcome questions, login and sign-up steps, the main menu, and the messages shown when you deposit, withdraw, or transfer money.
- `customer.py`: Contains the `Customer` class. It asks the user for inputs (like amounts and login details), checks for basic mistakes (such as typing text instead of a number), and connects the login and sign-up classes together.
- `login.py`: Contains the `Login` class. It checks if a username and password match a row in `datafile.csv`, handles deposits, withdrawals, and transfers, and saves updated balances back to the CSV file.
- `sign_up.py`: Contains the `Sign_up` class. It checks that the user's sign-up details are valid, creates `datafile.csv` with the right column headers if it does not exist yet, and adds the new user to the file.
- `colors.py`: Holds color codes that make the menus, prompts, success messages, and error messages easier to read in the terminal.
- `datafile.csv`: The file where all account data is stored. It has columns for `name`, `national ID`, `username`, `password`, `phone number`, `email address`, and `balance`.
- `test_project.py`: Contains tests using `pytest` for `deposit`, `withdraw`, `transfer`, and `checkout`. It uses temporary files so running the tests does not change your real `datafile.csv`.
- `requirements.txt`: Lists the libraries used in the project (`validators` and `pytest` are the ones you need to install).

## Sign-Up Rules

To create an account, your information needs to follow these rules:

- **National ID**: Must be exactly 14 digits.
- **Username**: Must be unique (not already taken) and use letters, numbers, underscores, or a dot.
- **Password**: Must be at least 4 characters long and include a lowercase letter, an uppercase letter, and a number.
- **Phone Number**: Must include a country code in this format: `+<country code> <3 digits>-<3 digits>-<4 digits>` (for example, `+1 123-456-7890`).
- **Email Address**: Optional, but if you enter one, it must be a valid email address.

## How to Run It

1. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the program:

   ```bash
   python project.py
   ```
> **Note:** `datafile.csv` starts empty, so choose `no` (and then `yes`) the first time you run the program to create an account before trying to log in.
3. Run the tests:

   ```bash
   pytest test_project.py
   ```

## AI Disclosure

I used Claude for hints on testing and debugging—including an example of using `monkeypatch` in `pytest`—and for guidance while writing this README.