"""
Challenge 05: Graph with Matplotlib

Sample Data:
Date,City,Temperature,Condition
21-01-2026,Badin,25.01,Sunny
22-01-2026,Badin,16.01,Rain
23-01-2026,Badin,18.01,Clouds
24-01-2026,Badin,14.01,Rain
25-01-2026,Badin,13.01,Clouds
26-01-2026,Badin,12.01,Clear
27-01-2026,Badin,11.01,Clear
28-01-2026,Badin,15.01,Rain

Plot graphs from this data
"""

import csv
from collections import defaultdict
import matplotlib.pyplot as plt

FILENAME = "weather_logs.csv"

def visualize_weather():
    dates = []
    temps = []
    conditions = defaultdict(int)

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                dates.append(row["Date"])
                temps.append(row["Temperature"])
                conditions[row["Condition"]] += 1
            except:
                continue
    
    if not dates:
        print("\nNo data is available")
        return
    
    plt.figure(figsize=(10, 7))
    plt.plot(dates, temps, marker='o')
    plt.title("Temperature Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.tight_layout()
    plt.grid(True)
    plt.show()

    plt.figure(figsize=(7, 5))
    plt.bar(conditions.keys(), conditions.values(), color='skyblue')
    plt.xlabel("Condition")
    plt.ylabel("Days")
    plt.show()

visualize_weather() 