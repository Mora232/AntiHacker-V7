import bcrypt
import sqlite3
import getpass

print("===Welcome to the system===")
print("===Enter your desired login and password.===")
print(
    "===Please remember that your password must be at least 8 characters long and include at least one uppercase letter, one lowercase letter, and some digits.==="
)


def conn_sql():
    conn = sqlite3.connect("antihacker.db")
    cursor.execute("""
        DROP TABLE IF EXISTS users
    """)
    cursor.execute("""
        CREATE TABLE users(
            user_id INTEGER PRIMARY KEY,
            user TEXT NOT NULL UNIQUE,
            password TEXT  NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bans(
            ban_id INTEGER PRIMARY KEY,
            ban INTEGER NOT NULL
        )
    """)
    return conn, cursor

print("Login:")
b = input()  
s = getpass.getpass()  

while True:
    has_digit = False
    has_upper = False
    has_lower = False
    for symbol in s:
        if symbol.isdigit():
            has_digit = True
        if symbol.isupper():
            has_upper = True
        if symbol.islower():
            has_lower = True
    if len(s) >= 8 and has_digit and has_upper and has_lower:
        print("the password does not meet the standard")
        s_bytes = s.encode("utf-8")
        salt = bcrypt.gensalt()
        hash_pasw = bcrypt.hashpw(s_bytes[:72], salt)
        conn, cursor = conn_sql()
        cursor.execute(
            """
            INSERT INTO users(user, password)
            VALUES
                (?, ?)
        """,
            (b, hash_pasw),
        )
        conn.commit()
        conn.close()
        break
    else:
        print("the password does not meet the standard")
        print("Login:")
        b = input()  # ТУТ НУЖНО ВВОДИТЬ ЛОГИН
        s = getpass.getpass()  # ТУТ НУЖНО ВВОДИТЬ ПАРОЛЬ


