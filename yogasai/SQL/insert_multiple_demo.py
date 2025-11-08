import sqlite3

try:
    connection = sqlite3.connect("john_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_records = [
        ("Kiran", "kiran@gmail.com", "AIML", 7.8),
        ("Akshatha", "akahatha@gmail.com", "ALML", 6.9),
        ("Navya", "navya@gmail.com", "AIML", 7.2),
        ("Chintu", "chintu@gmail.com", "AIML", 8.8),
        ]
    cursor.executemany(insert_data_query, student_records)
    connection.commit()
    print("All students Records Inserted Successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()
    