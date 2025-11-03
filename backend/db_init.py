import time
import mysql.connector
import os

db_config = {
    "host": os.environ.get("MYSQL_HOST", "db"),
    "user": os.environ.get("MYSQL_USER", "root"),
    "password": os.environ.get("MYSQL_PASSWORD", "example"),
    "database": os.environ.get("MYSQL_DATABASE", "expensesdb")
}

def wait_for_db():
    for i in range(10):
        try:
            conn = mysql.connector.connect(
                host=db_config["host"],
                user=db_config["user"],
                password=db_config["password"]
            )
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_config['database']}")
            conn.commit()
            cursor.close()
            conn.close()
            print("✅ Database is ready!")
            return
        except mysql.connector.Error as err:
            print(f"⏳ Waiting for database... ({i+1}/10)")
            time.sleep(5)
    raise Exception("❌ Database not ready after 10 tries.")

def create_table():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(100),
            amount DECIMAL(10,2),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Table ready!")

if _name_ == "_main_":
    wait_for_db()
    create_table()
