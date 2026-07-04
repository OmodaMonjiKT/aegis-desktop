from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTabWidget,
)

from PySide6.QtCore import QTimer

from app.widgets.line_graph import LineGraph
from app.widgets.system_info import SystemInfo

class DashboardPage(QWidget):

    def __init__(self, service):
        super().__init__()

        # ---------------- SERVICE ----------------
        self.service = service

        self.system_info = SystemInfo()

        # ---------------- GRAPHS ----------------
        self.cpu_graph = LineGraph("CPU Usage")
        self.ram_graph = LineGraph("RAM Usage")
        self.disk_graph = LineGraph("Disk Usage")
        self.net_graph = LineGraph("Network Download Speed")

        # ---------------- UI ----------------
        self.setup_ui()

        # ---------------- LIVE TIMER ----------------
        self.setup_timer()

    # ==================================================
    # UI SETUP
    # ==================================================
    def setup_ui(self):

        self.main_layout = QVBoxLayout(self)

        # ================= TOP STATS ROW (optional cards later) =================
        self.stats_row = QHBoxLayout()

        # If you have cards, enable later:
        # self.stats_row.addWidget(self.cpu_card)
        # self.stats_row.addWidget(self.ram_card)
        # self.stats_row.addWidget(self.disk_card)
        # self.stats_row.addWidget(self.battery_card)

        self.main_layout.addLayout(self.stats_row)

        # ================= TAB SYSTEM =================
        self.tabs = QTabWidget()

        # ---- CPU TAB ----
        cpu_tab = QWidget()
        cpu_layout = QVBoxLayout(cpu_tab)
        cpu_layout.addWidget(self.cpu_graph)
        self.tabs.addTab(cpu_tab, "CPU")

        # ---- RAM TAB ----
        ram_tab = QWidget()
        ram_layout = QVBoxLayout(ram_tab)
        ram_layout.addWidget(self.ram_graph)
        self.tabs.addTab(ram_tab, "RAM")

        # ---- DISK TAB ----
        disk_tab = QWidget()
        disk_layout = QVBoxLayout(disk_tab)
        disk_layout.addWidget(self.disk_graph)
        self.tabs.addTab(disk_tab, "DISK")

        # ---- NETWORK TAB ----
        net_tab = QWidget()
        net_layout = QVBoxLayout(net_tab)
        net_layout.addWidget(self.system_info)
        self.tabs.addTab(net_tab, "SYSTEM INFO")

        # ADD TABS TO MAIN LAYOUT
        self.main_layout.addWidget(self.tabs)

    # ==================================================
    # TIMER SETUP
    # ==================================================
    def setup_timer(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_live_data)
        self.timer.start(1000)
        print("TIMER STARTED")   # 1 second interval

    # ==================================================
    # LIVE DATA UPDATE LOOP
    # ==================================================
    def update_live_data(self):
        # -------- CPU --------
        cpu = self.service.get_cpu_usage()
        self.cpu_graph.update_value(cpu)

        # -------- RAM --------
        ram = self.service.get_memory_usage()
        self.ram_graph.update_value(ram)

        # -------- DISK --------
        disk = self.service.get_disk_usage()
        self.disk_graph.update_value(disk)

        # -------- NETWORK --------
        try:
            net = self.service.net.get_speed()

            down = net["download"]
            up = net["upload"]

            self.net_graph.update_value(down)

        except Exception as e:
            print("NET ERROR:", e)