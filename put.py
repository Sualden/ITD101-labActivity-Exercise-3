import psycopg2

coordinator = {"host": "localhost", "port": 1001, "dbname": "university_db", "user": "postgres", "password": "password123"}

print("--- [CLIENT-SERVER] Updating GPA on Coordinator ---")

try:
    conn = psycopg2.connect(**coordinator)
    cur = conn.cursor()
    # Update student ID 4 (adjust ID as needed)
    cur.execute("UPDATE students SET gpa = 4.0 WHERE student_id = 4;")
    conn.commit()
    print("Success! GPA Updated.")
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn: conn.close()