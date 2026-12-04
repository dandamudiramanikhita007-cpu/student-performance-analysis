
import sqlite3

# Connect to the database
connection = sqlite3.connect("database/student_performance.db")
cursor = connection.cursor()

# Read SQL queries from the file
with open("queries.sql", "r") as file:
    sql_queries = file.read()

# Separate individual queries
queries = sql_queries.split(";")

print("\n========== SQL QUERY RESULTS ==========")

query_number = 1

for query in queries:
    if query.strip():
        cursor.execute(query)

        results = cursor.fetchall()

        print("\nQUERY", query_number)
        print("-------------------------")

        # Display column names
        if cursor.description:
            columns = [column[0] for column in cursor.description]
            print(columns)

        # Display query results
        for row in results:
            print(row)

        query_number += 1

connection.close()

print("\n========== SQL ANALYSIS COMPLETED ==========")
print("All SQL queries executed successfully!")
