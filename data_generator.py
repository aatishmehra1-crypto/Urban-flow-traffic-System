import sqlite3
import random

# Connect to database
conn = sqlite3.connect("city.db")
cursor = conn.cursor()

# Locations (IMPORTANT: multiple cities, not just one)

locations = [
    "Park Circus",
    "Sealdah",
    "Howrah",
    "Esplanade",
    "Salt Lake",
    "New Town",
    "Gariahat",
    "EM Bypass"]

# Generate data
for i in range(500):

    location = random.choice(locations)
    hour = random.randint(6, 22)

    # Realistic traffic logic
    if 7 <= hour <= 10:
        vehicles = random.randint(150, 250)

    elif 17 <= hour <= 20:
        vehicles = random.randint(180, 300)

    elif 11 <= hour <= 16:
        vehicles = random.randint(80, 180)

    else:
        vehicles = random.randint(20, 80)

    cursor.execute("""
        INSERT INTO traffic (location, hour, vehicles)
        VALUES (?, ?, ?)
    """, (location, hour, vehicles))

conn.commit()
conn.close()

print("Data generation completed successfully!")