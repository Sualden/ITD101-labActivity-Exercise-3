import psycopg2

coordinator = {"host": "localhost", "port": 1001, "dbname": "university_db", "user": "postgres", "password": "password123"}

print("--- [CLIENT-SERVER] Reading Students from Coordinator ---")

try:
    conn = psycopg2.connect(**coordinator)
    cur = conn.cursor()
    cur.execute("SELECT student_id, name, department FROM students;")
    for row in cur.fetchall():
        print(row)
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn: conn.close()