
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Database location
DATABASE = "database/student_performance.db"


# Connect to SQLite database
def get_database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Dashboard page
@app.route("/dashboard")
def dashboard():

    connection = get_database_connection()
    cursor = connection.cursor()

    # 1. Total students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    # 2. Average final grade
    cursor.execute("SELECT ROUND(AVG(G3), 2) FROM students")
    average_grade = cursor.fetchone()[0]

    # 3. Passed students
    cursor.execute("SELECT COUNT(*) FROM students WHERE G3 >= 10")
    pass_count = cursor.fetchone()[0]

    # 4. Failed students
    cursor.execute("SELECT COUNT(*) FROM students WHERE G3 < 10")
    fail_count = cursor.fetchone()[0]

    # 5. Pass percentage
    if total_students > 0:
        pass_percentage = round((pass_count / total_students) * 100, 2)
        fail_percentage = round((fail_count / total_students) * 100, 2)
    else:
        pass_percentage = 0
        fail_percentage = 0

    connection.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        average_grade=average_grade,
        pass_count=pass_count,
        fail_count=fail_count,
        pass_percentage=pass_percentage,
        fail_percentage=fail_percentage
    )


# Student records page with search
@app.route("/students")
def students():

    search = request.args.get("search", "").strip()

    connection = get_database_connection()
    cursor = connection.cursor()

    if search:
        cursor.execute("""
            SELECT school, sex, age, studytime, failures,
                   absences, G1, G2, G3
            FROM students
            WHERE school LIKE ?
               OR sex LIKE ?
               OR CAST(age AS TEXT) LIKE ?
            ORDER BY G3 DESC
            LIMIT 50
        """, (f"%{search}%", f"%{search}%", f"%{search}%"))
    else:
        cursor.execute("""
            SELECT school, sex, age, studytime, failures,
                   absences, G1, G2, G3
            FROM students
            ORDER BY G3 DESC
            LIMIT 50
        """)

    student_records = cursor.fetchall()
    connection.close()

    return render_template(
        "students.html",
        student_records=student_records,
        search=search
    )


# Start Flask application

# SQL Insights page
@app.route("/insights")
def insights():

    connection = get_database_connection()
    cursor = connection.cursor()

    # 1. Gender-wise average performance
    cursor.execute("""
        SELECT sex, ROUND(AVG(G3), 2) AS average_grade
        FROM students
        GROUP BY sex
    """)
    gender_data = cursor.fetchall()

    # 2. Study-time-wise average performance
    cursor.execute("""
        SELECT studytime, ROUND(AVG(G3), 2) AS average_grade
        FROM students
        GROUP BY studytime
        ORDER BY studytime
    """)
    study_data = cursor.fetchall()

    # 3. Previous failures vs average performance
    cursor.execute("""
        SELECT failures, ROUND(AVG(G3), 2) AS average_grade
        FROM students
        GROUP BY failures
        ORDER BY failures
    """)
    failure_data = cursor.fetchall()

    # 4. Top 5 students
    cursor.execute("""
        SELECT school, sex, age, G3
        FROM students
        ORDER BY G3 DESC
        LIMIT 5
    """)
    top_students = cursor.fetchall()

    # 5. Pass and fail statistics
    cursor.execute("""
        SELECT
            SUM(CASE WHEN G3 >= 10 THEN 1 ELSE 0 END) AS passed,
            SUM(CASE WHEN G3 < 10 THEN 1 ELSE 0 END) AS failed
        FROM students
    """)
    result = cursor.fetchone()


    passed = result["passed"]
    failed = result["failed"]

    # Prepare database results for interactive charts
    gender_labels = ["Female" if row["sex"] == "F" else "Male"
                     for row in gender_data]
    gender_values = [row["average_grade"] for row in gender_data]

    study_labels = [row["studytime"] for row in study_data]
    study_values = [row["average_grade"] for row in study_data]

    failure_labels = [row["failures"] for row in failure_data]
    failure_values = [row["average_grade"] for row in failure_data]

    connection.close()


    return render_template(
        "insights.html",
        gender_data=gender_data,
        study_data=study_data,
        failure_data=failure_data,
        top_students=top_students,
        passed=passed,
        failed=failed,
        gender_labels=gender_labels,
        gender_values=gender_values,
        study_labels=study_labels,
        study_values=study_values,
        failure_labels=failure_labels,
        failure_values=failure_values
    )

if __name__ == "__main__":
    app.run(debug=True)
