from main import load_key
from cryptography.fernet import Fernet


def authorization(login, password, fer):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            my_login, my_password = data.split("|")
            my_password = fer.decrypt(my_password.encode()).decode()
            if my_login == login and my_password == password:
                print("вы авторизовны")
                return True
            else:
                print("неверный логин или пароль")
                return False


def main():
    key = load_key()
    fer = Fernet(key)
    while True:
        login = input("введите логин: ")
        password = input("введите пароль:")
        if authorization(login, password, fer):
            break


if __name__ == "__main__":
    main()
