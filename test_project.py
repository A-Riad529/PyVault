# I used an AI assistant (Claude) for hints on testing and debugging,
# including an example of some pytest methods
import project # main_screen, deposit, withdraw, transfer, authenticate_user, get_user
import customer
from colors import *
import pytest

def test_deposit(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "datafile.csv").write_text(
        "name,national ID,username,password,phone number,email address,balance\n"
        "test,12345678963214,test123,Test123*,+1 123-456-7895,,100\n"
    )
    member = customer.Customer("test")
    member.account.username = "test123"
    member.account.password = "Test123*"
    #valid deposit
    monkeypatch.setattr("builtins.input", lambda word: 50)
    result = project.deposit(member)
    assert f"{bold}{blue}You deposited{reset}{green} ${member.amount_to_deposit}{reset} {bold}{blue}to your account successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset} {green}${member.balance}{reset}" in result
    assert member.balance == 150.0
    #invalid deposit
    monkeypatch.setattr("builtins.input", lambda word: -50)
    assert project.deposit(member) == ""

def test_withdraw(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "datafile.csv").write_text(
        "name,national ID,username,password,phone number,email address,balance\n"
        "test,12345678963214,test123,Test123*,+1 123-456-7895,,100\n"
    )
    member = customer.Customer("test")
    member.account.username = "test123"
    member.account.password = "Test123*"
    #valid withdraw
    monkeypatch.setattr("builtins.input", lambda word: 50)
    result = project.withdraw(member)
    assert f"{bold}{blue}You withdrew{reset}{green} ${member.Amount_to_withdraw}{reset} {bold}{blue}from your account successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset}{green} ${member.balance}{reset}" in result
    assert float(member.balance) == 50.0
    #invalid withdraw1
    monkeypatch.setattr("builtins.input", lambda word: -50)
    assert project.withdraw(member) == ""
    assert float(member.balance) == 50.0
    #invalid withdraw2
    monkeypatch.setattr("builtins.input", lambda word: 100)
    assert project.withdraw(member) == ""
    assert float(member.balance) == 50.0

def test_transfer(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "datafile.csv").write_text(
        "name,national ID,username,password,phone number,email address,balance\n"
        "test_send,12345678963214,test_send123,Test_send123*,+1 123-456-7895,,100\n"
        "test_receive,12345678963216,test_receive123,Test_receive123*,+1 123-456-5987,,100\n"
    )
    member1 = customer.Customer("test_send")
    member1.account.username = "test_send123"
    member1.account.password = "Test_send123*"
    member2 = customer.Customer("test_receive")
    member2.account.username = "test_receive123"
    member2.account.password = "Test_receive123*"
    #valid transfer
    monkeypatch.setattr("builtins.input", lambda word: "test_receive123" if "Who" in word else 20)
    result = project.transfer(member1)
    assert f"{bold}{blue}You transferred{reset}{green} ${member1.transfer_amount}{reset}{bold}{blue} to {reset}{purple}{member1.transfer_account}{reset} {bold}{blue}successfully{reset}\n<-------------------------------------------------->\n{bold}{blue}Your current balance is{reset}{green} ${member1.balance}{reset}" in result
    assert float(member1.balance) == 80.0
    member2.account.account(member2.account.username, member2.account.password)
    assert float(member2.balance) == 120.0
    #invalid transfer1
    monkeypatch.setattr("builtins.input", lambda word: "test_receive123" if "Who" in word else -20)
    assert project.transfer(member1) == ""
    assert float(member1.balance) == 80.0
    member2.account.account(member2.account.username, member2.account.password)
    assert float(member2.balance) == 120.0
    #invalid transfer2
    monkeypatch.setattr("builtins.input", lambda word: "test_receive123" if "Who" in word else 100)
    assert project.transfer(member1) == ""
    assert float(member1.balance) == 80.0
    member2.account.account(member2.account.username, member2.account.password)
    assert float(member2.balance) == 120.0

def test_checkout(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda word: "yes")
    assert project.checkout() == "yes"
    monkeypatch.setattr("builtins.input", lambda word: "no")
    with pytest.raises(SystemExit):
        project.checkout()
    monkeypatch.setattr("builtins.input", lambda word: "")
    with pytest.raises(ValueError):
        project.checkout()
