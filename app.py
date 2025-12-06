from flask import Flask, render_template, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# ---------------------------
# Use INTERNAL URL in Render
# ---------------------------
DATABASE_URL = os.getenv("DATABASE_URL")  # Put internal URL in Render

def get_connection():
    return psycopg2.connect(DATABASE_URL)


# Create table automatically
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name TEXT
            )
        """)
        conn.commit()


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Add user from HTML form
@app.route("/add_user", methods=["POST"])
def add_user():
    username = request.form.get("username")

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO users (name) VALUES (%s)", (username,))
            conn.commit()

    return "User Added! <br><br><a href='/'>Back</a>"


# API to get all users
@app.route("/users")
def get_users():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM users")
            data = cur.fetchall()

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
