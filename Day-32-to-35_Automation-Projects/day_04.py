"""
Challenge 04: Real-Time System Resource Monitor

Goal:
- Monitor your system's CPU, RAM, and Disk usage
- Print updates every few seconds
- Warn user if CPU or RAM usage exceeds 80%
- Runs in terminal as a live dashboard

Teaches: psutil, formatting, real-time monitoring, conditional logic
Tools: psutil, time
"""

import psutil
import time
import os

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_stats():
    print("🔥" * 30) 
    print("⭐ System Resource Monitor ⭐")

    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory()
    disk_usage = psutil.disk_usage('/')

    print(f"CPU USAGE: {cpu_usage}")
    print(f"RAM USAGE: {ram_usage.percent}% ({round(ram_usage.used / 1e9, 2)} GB used of {round(ram_usage.total / 1e9, 2)} GB)")
    print(f"DISK USAGE: {disk_usage.percent}% ({round(disk_usage.used / 1e9, 2)} GB used of {round(disk_usage.total / 1e9, 2)} GB)")
    print("🔥" * 30) 

if __name__ == "__main__":
    try:
        while True:
            clear_console()
            show_stats()
            time.sleep(5)
    except KeyboardInterrupt:
        print("Monitoring Stopped....")
