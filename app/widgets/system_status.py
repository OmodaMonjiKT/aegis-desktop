from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class SystemStatus(QWidget):

    def __init__(self):
        super().__init__()

        self.cpu = QLabel("CPU: 0%")
        self.ram = QLabel("RAM: 0%")
        self.disk = QLabel("DISK: 0%")
        self.battery = QLabel("BAT: N/A")

        self.setup_ui()

    def setup_ui(self):

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)

        for label in [
            self.cpu,
            self.ram,
            self.disk,
            self.battery,
        ]:
            label.setAlignment(Qt.AlignCenter)
            layout.addWidget(label)

    def update_status(self, cpu, ram, disk, battery):
        #cpu
        self.cpu.setText(f"CPU: {cpu:.1f}%")
        self.cpu.setStyleSheet(
            f"color:{self.get_color(cpu)};"
        )
        #ram
        self.ram.setText(f"RAM: {ram:.1f}%")
        self.ram.setStyleSheet(
            f"color:{self.get_color(ram)};"
        )
        #disk
        self.disk.setText(f"DISK: {disk:.1f}%")
        self.disk.setStyleSheet(
            f"color:{self.get_color(disk)};"
        )
        #battery
        if battery is None:
            self.battery.setText("BAT: N/A")
        else:
            self.battery.setText(f"BAT: {battery:.0f}%")
            self.battery.setStyleSheet(
                f"color:{self.get_color(battery)};"
            )

    def get_color(self, value):

        if value < 50:
            return "#4CAF50"     # Green

        elif value < 80:
            return "#FFC107"     # Yellow

        return "#F44336"         # Red        