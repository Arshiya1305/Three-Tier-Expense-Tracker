from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(_name_)

db_config = {
    "host": os.environ.get("MYSQL_HOST", "db"),
    "user": os.environ.get("MYSQL_USER", "root"),
    "password": os.environ.get("MYSQL_PASSWORD", "example"),
    "database": os.environ.get("MYSQL_DATABASE", "expensesdb")
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM expenses ORDER BY created_at DESC")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(rows)

@app.route("/api/expenses", methods=["POST"])
def add_expense():
    data = request.json
    title = data.get("title")
    amount = data.get("amount")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expenses (title, amount) VALUES (%s, %s)", (title, amount))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Expense added!"}), 201

@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
