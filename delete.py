import psycopg2

coordinator = {"host": "localhost", "port": 1001, "dbname": "university_db", "user": "postgres", "password": "password123"}

print("--- [CLIENT-SERVER] Deleting Student from Coordinator ---")

try:
    conn = psycopg2.connect(**coordinator)
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE student_id = 4;")
    conn.commit()
    print("Success! Student Deleted.")
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn: conn.close()