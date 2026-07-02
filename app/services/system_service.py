import psutil
import platform


class SystemService:
    def get_cpu_usage(self):
        return psutil.cpu_percent(interval=0.1)

    def get_memory_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        return psutil.disk_usage("/").percent

    def get_system_info(self):
        return {
            "os": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "processor": platform.processor(),
        }
    def get_battery(self):

        battery = psutil.sensors_battery()

        if battery:
            return battery.percent

        return None