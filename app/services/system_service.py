import psutil
import platform
import socket
import time
from app.models.system_info import SystemInfo

import psutil
import time

class NetworkTracker:

    def __init__(self):
        self.last = psutil.net_io_counters()
        self.last_time = time.time()

    def get_speed(self):
        now = psutil.net_io_counters()
        now_time = time.time()

        interval = now_time - self.last_time

        sent_speed = (now.bytes_sent - self.last.bytes_sent) / interval
        recv_speed = (now.bytes_recv - self.last.bytes_recv) / interval

        self.last = now
        self.last_time = now_time

        return {
            "upload": sent_speed / 1024,   # KB/s
            "download": recv_speed / 1024
        }

class SystemService:
    def __init__(self):
        self.net = NetworkTracker()
    def get_cpu_usage(self):
        return psutil.cpu_percent(interval=0.1)

    def get_memory_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        return psutil.disk_usage("/").percent

    def get_network_usage(self):
        net = psutil.net_io_counters()
        return {
            "sent": net.bytes_sent,
            "recv": net.bytes_recv
        }

    def get_system_info(self):
        return {
            "os": platform.system(),
            "release": platform.release(),
            "hostname": self.get_hostname(),
            "cpu": platform.processor(),
            "ram": self.get_total_ram(),
            "arch": platform.machine(),
            "uptime": self.get_uptime(),
        }
    def get_battery(self):

        battery = psutil.sensors_battery()

        if battery:
            return battery.percent

        return None
    def get_hostname(self):
        return socket.gethostname()
    
    def get_total_ram(self):
        ram = psutil.virtual_memory().total
        return round(ram / (1024 ** 3), 2)
    
    def get_uptime(self):
        seconds = time.time() - psutil.boot_time()

        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)

        return f"{hours}h {minutes}m"