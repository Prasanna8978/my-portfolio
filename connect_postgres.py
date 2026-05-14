# ================================
# Connect Python to PostgreSQL!
# ================================
import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host     = "localhost",
    database = "portfolio",
    user     = "prasanna"
)

# Create cursor (like a pen to write queries)
cursor = conn.cursor()

# Run a query
cursor.execute("SELECT * FROM employees")

# Get all results
rows = cursor.fetchall()

print("--- Employees from PostgreSQL ---")
for row in rows:
    print(row)

# Close connection
cursor.close()
conn.close()
print("\n✅ Connection closed!")