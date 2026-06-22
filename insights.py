import sqlite3
import pandas as pd

conn = sqlite3.connect("city.db")

df = pd.read_sql_query("SELECT * FROM traffic", conn)

# Insight 1: Most congested location
busy_location = df.groupby("location")["vehicles"].mean().idxmax()

# Insight 2: Peak traffic hour
peak_hour = df.groupby("hour")["vehicles"].mean().idxmax()

# Insight 3: Overall average traffic
avg_traffic = df["vehicles"].mean()

print("\n🚦 URBANFLOW INSIGHTS")
print("----------------------")
print("Most Congested Location:", busy_location)
print("Peak Traffic Hour:", peak_hour)
print("Average Traffic:", round(avg_traffic, 2))

conn.close()