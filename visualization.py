import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect database
conn = sqlite3.connect("city.db")

# Load data into DataFrame
df = pd.read_sql_query("SELECT * FROM traffic", conn)

# Group by location
location_data = df.groupby("location")["vehicles"].mean()

# Plot
plt.figure()
location_data.plot(kind="bar")
plt.title("Average Traffic by Location")
plt.xlabel("Location")
plt.ylabel("Average Vehicles")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

conn.close()