import project # main_screen, deposit, withdraw, transfer, authenticate_user, get_user
import customer
import login
import sign_up
import pytest

def test_deposit():
    ...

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
    

def test_authenticate_user():
    ...

def test_get_user():
    ...