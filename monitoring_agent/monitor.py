import psutil
import time
import requests
from datetime import datetime

API_URL = "http://localhost:8000/api/metrics/"

def get_metrics():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    return cpu, ram, disk

def send_metrics(cpu, ram, disk):
    try:
        response = requests.post(API_URL, json={
            "cpu": cpu,
            "ram": ram,
            "disk": disk
        })
        if response.status_code == 200:
            print(f"  ✓ Saved to database (id: {response.json()['id']})")
        else:
            print(f"  ✗ Failed to save: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("  ✗ Cannot reach backend — is it running?")

def check_thresholds(cpu, ram, disk):
    alerts = []
    if cpu > 85:
        alerts.append(f"ALERT: CPU is high — {cpu}%")
    if ram > 85:
        alerts.append(f"ALERT: RAM is high — {ram}%")
    if disk > 90:
        alerts.append(f"ALERT: Disk is nearly full — {disk}%")
    return alerts

def check_logs(log_path="monitoring_agent/app.log"):
    try:
        with open(log_path, "r") as f:
            lines = f.readlines()
        errors = [l.strip() for l in lines if "ERROR" in l]
        if errors:
            print(f"  LOG: {len(errors)} error(s) found in logs")
            for e in errors[-3:]:
                print(f"       {e}")
    except FileNotFoundError:
        pass

def monitor_loop():
    print("SentinelAI monitoring started...")
    print("Press Ctrl+C to stop\n")

    while True:
        now = datetime.now().strftime("%H:%M:%S")
        cpu, ram, disk = get_metrics()

        print(f"[{now}]  CPU: {cpu}%  |  RAM: {ram}%  |  Disk: {disk}%")

        alerts = check_thresholds(cpu, ram, disk)
        for alert in alerts:
            print(f"  ⚠  {alert}")

        check_logs()
        send_metrics(cpu, ram, disk)

        time.sleep(5)

if __name__ == "__main__":
    monitor_loop()