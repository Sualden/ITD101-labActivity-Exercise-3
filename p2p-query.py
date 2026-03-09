import psycopg2

print("=== [PEER-TO-PEER] Aggregating Data Across Network ===\n")

nodes = [
    {"port": 1001, "name": "Coordinator"},
    {"port": 1002, "name": "Node 2"},
    {"port": 1003, "name": "Node 3"}
]

total = 0

for node in nodes:
    try:
        conn = psycopg2.connect(host="localhost", port=node["port"], dbname="university_db", user="postgres", password="password123")
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM students;")
        count = cur.fetchone()[0]
        total += count
        print(f"Node {node['name']} (Port {node['port']}) has {count} students.")
        conn.close()
    except Exception as e:
        print(f"Failed to connect to {node['name']}: {e}")

print(f"\nAggregated Network Total: {total} students.")