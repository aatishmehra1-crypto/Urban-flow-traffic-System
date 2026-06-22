import sqlite3

# Create/connect to database
conn = sqlite3.connect("city.db")

# Create cursor
cursor = conn.cursor()

# Create traffic table
cursor.execute("""
CREATE TABLE IF NOT EXISTS traffic (
    id INTEGER PRIMARY KEY,
    location TEXT,
    hour INTEGER,
    vehicles INTEGER
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database and table created successfully!")
