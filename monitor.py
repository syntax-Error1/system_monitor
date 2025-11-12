import psutil
import time
from datetime import datetime

def get_system_stats():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    uptime = datetime.now() - datetime.fromtimestamp(psutil.boot_time())

    return {
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "uptime": str(uptime).split('.')[0]
    }

if __name__ == "__main__":
    while True:
        stats = get_system_stats()
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
              f"CPU: {stats['cpu']}% | RAM: {stats['memory']}% | "
              f"Disk: {stats['disk']}% | Uptime: {stats['uptime']}")
        time.sleep(5)


        with open("system_log.txt", "a") as f:
            f.write(f"{datetime.now()} | {stats}\n")