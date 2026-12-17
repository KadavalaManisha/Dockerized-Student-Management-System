from flask import Flask, request, redirect, render_template_string
import pymysql
import os
import time

app = Flask(__name__)

def get_connection():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST", "db"),
        user=os.getenv("MYSQL_USER", "appuser"),
        password=os.environ["MYSQL_PASSWORD"],
        database=os.getenv("MYSQL_DATABASE", "students"),
        cursorclass=pymysql.cursors.DictCursor
    )

def initialize_database():
    for attempt in range(30):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS students (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL
                    )
                """)
            connection.commit()
            connection.close()
            print("Database connected successfully!")
            return
        except pymysql.MySQLError as error:
            print(f"Waiting for MySQL: {error}")
            time.sleep(2)

    raise RuntimeError("Could not connect to MySQL")

@app.route("/")
def home():
    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
    connection.close()

    return render_template_string("""
        <h1>Student Management System</h1>
        <form action="/add" method="POST">
            <input name="name" placeholder="Student Name" required>
            <button>Add Student</button>
        </form>
        <h2>Student List</h2>
        {% for student in students %}
            <p>{{ student.id }}. {{ student.name }}</p>
        {% endfor %}
    """, students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()

    if name:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO students (name) VALUES (%s)", (name,)
            )
        connection.commit()
        connection.close()

    return redirect("/")

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)