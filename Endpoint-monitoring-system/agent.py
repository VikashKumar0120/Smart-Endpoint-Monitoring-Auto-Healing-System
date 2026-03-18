import psutil
import time
import os
from datetime import datetime

def get_system_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    return {
        "timestamp": str(datetime.now()),
        "cpu": cpu,
        "memory": memory,
        "disk": disk
    }

def check_alerts(data):
    alerts = []

    if data["cpu"] > 90:
        alerts.append("High CPU Usage")

    if data["memory"] > 90:
        alerts.append("High Memory Usage")

    if data["disk"] > 85:
        alerts.append("Low Disk Space")

    return alerts

def auto_heal(alerts):
    for alert in alerts:
        if alert == "Low Disk Space":
            print("🧹 Cleaning temp files...")
            os.system("del /q/f/s %TEMP%\*")
        elif alert == "High CPU Usage":
            print("⚡ High CPU detected. Consider closing heavy applications.")
        elif alert == "High Memory Usage":
            print("🔄 High memory usage detected. Consider restarting apps.")

def monitor():
    while True:
        data = get_system_metrics()
        alerts = check_alerts(data)

        print("\nSystem Metrics:", data)

        if alerts:
            print("🚨 ALERTS:", alerts)
            auto_heal(alerts)

        time.sleep(5)

if __name__ == "__main__":
    monitor()
