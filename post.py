import psycopg2

# Central Coordinator (Node 1)
coordinator = {"host": "localhost", "port": 1001, "dbname": "university_db", "user": "postgres", "password": "password123"}

print("--- [CLIENT-SERVER] Adding Student to Coordinator ---")

try:
    conn = psycopg2.connect(**coordinator)
    cur = conn.cursor()
    cur.execute("INSERT INTO students (name, department, gpa, year, campus) VALUES (%s, %s, %s, %s, %s);",
                ("Ken Rasman", "Computer Science", 3.9, 1, "Manila"))
    conn.commit()
    print("Success! Student added to Coordinator.")
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn: conn.close()