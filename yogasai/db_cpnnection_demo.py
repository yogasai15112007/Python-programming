import sqlite3

try:
    # Connect to the database
    connection = sqlite3.connect('yogasai_db.db')
    cursor = connection.cursor()

    # select and print data
    cursor.execute("SELECT * FROM yogasai")
    print("student in the database")
    for row in cursor.fetchall():
        print(row)

except sqlite3.Error as e:
    print(f"SQlite error: {e}")

finally:
    if connection:
        cursor.close()