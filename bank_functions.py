from db_config import get_connection


def login(account_number, pin):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM accounts WHERE account_number=%s AND pin=%s"
    cursor.execute(query, (account_number, pin))

    result = cursor.fetchone()

    conn.close()
    return result


def check_balance(account_number):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT balance FROM accounts WHERE account_number=%s", (account_number,))
    balance = cursor.fetchone()[0]

    conn.close()
    print(f"Current balance: ${balance}")


def deposit(account_number, amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_number=%s",
                   (amount, account_number))

    conn.commit()
    conn.close()

    print("Deposit successful.")


def withdraw(account_number, amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT balance FROM accounts WHERE account_number=%s", (account_number,))
    balance = cursor.fetchone()[0]

    if balance >= amount:
        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_number=%s",
            (amount, account_number)
        )
        conn.commit()
        print("Withdrawal successful.")
    else:
        print("Insufficient funds.")

    conn.close()


def open_account(account_number, pin, name, balance):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO accounts VALUES (%s,%s,%s,%s)",
        (account_number, pin, name, balance)
    )

    conn.commit()
    conn.close()

    print("Account created.")


def close_account(account_number):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM accounts WHERE account_number=%s", (account_number,))
    conn.commit()

    conn.close()
    print("Account closed.")


def modify_account(account_number, new_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE accounts SET name=%s WHERE account_number=%s",
        (new_name, account_number)
    )

    conn.commit()
    conn.close()

    print("Account updated.")