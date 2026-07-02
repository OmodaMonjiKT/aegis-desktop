from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout

#update data start
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QGridLayout, QVBoxLayout

from app.widgets.info_card import InfoCard
from app.services.system_service import SystemService
#update data end

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        self.service = SystemService()

        self.cpu_card = InfoCard("CPU")
        self.ram_card = InfoCard("RAM")
        self.disk_card = InfoCard("Disk")
        self.battery_card = InfoCard("Battery")

        self.timer = QTimer()

        self.setup_ui()
        self.setup_timer()

    def setup_ui(self):

        layout = QVBoxLayout(self)

        grid = QGridLayout()

        grid.addWidget(self.cpu_card,0,0)
        grid.addWidget(self.ram_card,0,1)
        grid.addWidget(self.disk_card,0,2)
        grid.addWidget(self.battery_card,0,3)

        layout.addLayout(grid)
        layout.addStretch()
    
    def setup_timer(self):

        self.timer.timeout.connect(self.update_cards)

        self.timer.start(1000)

        self.update_cards()

    def update_cards(self):

        self.cpu_card.set_value(
            f"{self.service.get_cpu_usage()} %"
        )

        self.ram_card.set_value(
            f"{self.service.get_memory_usage()} %"
        )

        self.disk_card.set_value(
            f"{self.service.get_disk_usage()} %"
        )

        battery = self.service.get_battery()

        if battery is None:
            self.battery_card.set_value("N/A")
        else:
            self.battery_card.set_value(f"{battery:.2f}%")