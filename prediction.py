import sqlite3
import pandas as pd

conn = sqlite3.connect("city.db")

df = pd.read_sql_query("SELECT * FROM traffic", conn)

hourly_avg = df.groupby("hour")["vehicles"].mean()

print("\nTRAFFIC PREDICTIONS")
print("-------------------")

for hour in [8, 12, 18]:
    if hour in hourly_avg.index:
        print(
            f"Predicted traffic at {hour}:00 = "
            f"{round(hourly_avg[hour], 2)} vehicles"
        )

conn.close()