import time
import bcrypt
import sqlite3
import getpass

attempts = 0
max_attempts = 3

time_start = time.perf_counter()

def conn_sql():
    conn = sqlite3.connect("antihacker.db")
    cursor = conn.cursor()
    return conn, cursor

def passw_hash():
    conn, cursor = conn_sql()
    cursor.execute("""
        SELECT password FROM users LIMIT 1
    """)
    hash = cursor.fetchone()[0]
    conn.close()
    return hash

def table_attempts():
    conn, cursor = conn_sql()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS table_att(
            attempts_id INTEGER PRIMARY KEY,
            attempts INTEGER NOT NULL
        )
    """)
    cursor.execute("""
        INSERT OR IGNORE INTO table_att(attempts_id, attempts)
        VALUES
            (1, 0)
    """)
    conn.commit()
    conn.close()

def ban_list():
    conn, cursor = conn_sql()
    cursor.execute("""
        INSERT INTO bans(ban) 
        VALUES 
            (1)
    """)
    conn.commit()
    conn.close()


def add_attempts():
    conn, cursor = conn_sql()
    cursor.execute("""
        UPDATE table_att
        SET attempts = attempts + 1
    """)
    conn.commit()
    conn.close()

def del_attempts():
    conn, cursor = conn_sql()
    cursor.execute("""
        UPDATE table_att
        SET attempts = 0
    """)
    conn.commit()
    conn.close()

def main():
    table_attempts()

    while True:
                conn, cursor = conn_sql()
                cursor.execute("""
                    SELECT attempts 
                    FROM table_att
                """)
                attempts = cursor.fetchone()[0]
                if attempts == 3:
                    print("Entry prohibited")
                    del_attempts()
                    break
                else:
                    pass
                user_input = getpass.getpass('Enter password: ').encode('utf-8')
                if bcrypt.checkpw(user_input, passw_hash()):
                    print('Entry permitted')
                    del_attempts()
                    break
                else:
                    add_attempts()
                    attempts += 1
                    print(f"Incorrect password entered, remaining attempts: {max_attempts - attempts} attempts")
                    if attempts >= max_attempts:
                        print("Try again in 120 seconds")
                        time.sleep(120)
                        del_attempts()



    time_end = time.perf_counter()
    print(f"session time: {time_end - time_start:.2f}")

if __name__ == "__main__":
    main()