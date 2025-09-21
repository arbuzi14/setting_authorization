from cryptography.fernet import Fernet
import os


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)


def load_key():
    with open("key.key", "rb") as f:
        key_text = f.read()
    return key_text


def add(fer):
    login = input("введите логин: ")
    password = input("введите пароль: ")
    with open("password.txt", "a", encoding="UTF-8") as f:
        f.write(f"{login}|{fer.encrypt(password.encode()).decode()}\n")


def view(fer):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            login, password = data.split("|")
            password = fer.decrypt(password.encode()).decode()
            print(f"логин:{login} | Пароль: {password}")


def main():
    if not os.path.exists("key.key"):
        write_key()
    key = load_key()
    fer = Fernet(key)
    while True:
        choice = input("""
        Хотите добавить новый пароль
        или посмотреть уже существущие 1.
        2. Добавить?
        Нажмите 3 чтобы выйти:
        """)
        if choice == "1":
            view(fer)
        elif choice == "2":
            add(fer)
        elif choice == "3":
            break


if __name__ == "__main__":
    main()
