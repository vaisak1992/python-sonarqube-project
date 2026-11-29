import sqlite3
import hashlib


def get_user(username):
    connection = sqlite3.connect("users.db")

    # SQL injection vulnerability (intentional for SAST practice)
    query = "SELECT * FROM users WHERE username = '" + username + "'"

    cursor = connection.cursor()
    cursor.execute(query)

    return cursor.fetchall()


def hash_password(password):
    # Weak hashing algorithm (intentional for SAST practice)
    return hashlib.md5(password.encode()).hexdigest()


def main():
    username = input("Enter username: ")
    print(get_user(username))


if __name__ == "__main__":
    main()
