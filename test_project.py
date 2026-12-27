import project # main_screen, deposit, withdraw, transfer, authenticate_user, get_user
import customer
from colors import *
import pytest

def test_deposit(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "datafile.csv").write_text(
        "name,national ID,username,password,phone number,email address,balance\n"
        "Test,12345678963214,test123,Test123*,+1 123-456-7895,,100\n"
    )
    member = customer.Customer("Test")
    member.account.username = "test123"
    member.account.password = "Test123*"
    monkeypatch.setattr("builtins.input", lambda word: 50)
    result = project.deposit(member)
    assert f"{bold}{blue}You deposited{reset}{green} ${member.amount_to_deposit}{reset} {bold}{blue}to your account successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset} {green}${member.balance}{reset}" in result
    assert member.balance == 150.0

    # 5. A silly amount
    monkeypatch.setattr("builtins.input", lambda word: -50)
    assert project.deposit(member) == ""

def test_withdraw():
    ...

def test_transfer():
    ...

def test_checkout(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda word: "yes")
    assert project.checkout() == "yes"
    monkeypatch.setattr("builtins.input", lambda word: "no")
    with pytest.raises(SystemExit):
        project.checkout()
    monkeypatch.setattr("builtins.input", lambda word: "")
    with pytest.raises(ValueError):
        project.checkout()
    