
import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/cleaned_student_data.csv")

# Connect to SQLite database
connection = sqlite3.connect("database/student_performance.db")

# Store dataset in database
df.to_sql(
    "students",
    connection,
    if_exists="replace",
    index=False
)

# Check total records stored
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM students")
total_students = cursor.fetchone()[0]

print("\n========== DATABASE CREATED ==========")
print("Database: database/student_performance.db")
print("Table: students")
print("Total student records stored:", total_students)

# Display table columns
cursor.execute("PRAGMA table_info(students)")
columns = cursor.fetchall()

print("\nDatabase table columns:")
for column in columns:
    print(column[1])

connection.close()

print("\nDatabase created and verified successfully!")
