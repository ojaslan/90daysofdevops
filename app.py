import psutil
from datetime import datetime

def check_server_health():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    print("\n===== SERVER HEALTH REPORT =====")
    print("Timestamp:", datetime.now())
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory}%")
    print(f"Disk Usage: {disk}%")

    if cpu > 80 or memory > 80 or disk > 80:
        print("STATUS: WARNING - High resource usage!")
    else:
        print("STATUS: HEALTHY")

if __name__ == "__main__":
    check_server_health()