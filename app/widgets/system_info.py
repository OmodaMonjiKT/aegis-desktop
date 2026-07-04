from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFormLayout,
)

class SystemInfo(QWidget):

    def __init__(self):
        super().__init__()

        self.label = QLabel()

        self.os_label = QLabel()
        self.release_label = QLabel()
        self.hostname_label = QLabel()
        self.cpu_label = QLabel()
        self.ram_label = QLabel()
        self.arch_label = QLabel()
        self.uptime_label = QLabel()

        layout = QFormLayout(self)

        layout.addRow("OS", self.os_label)
        layout.addRow("Release", self.release_label)
        layout.addRow("Hostname", self.hostname_label)
        layout.addRow("CPU", self.cpu_label)
        layout.addRow("RAM", self.ram_label)
        layout.addRow("Architecture", self.arch_label)
        layout.addRow("Uptime", self.uptime_label)
        layout.addWidget(self.label)

    def update_info(self, info):

        self.os_label.setText(info["os"])
        self.release_label.setText(info["release"])
        self.hostname_label.setText(info["hostname"])
        self.cpu_label.setText(info["cpu"])
        self.ram_label.setText(f"{info['ram']} GB")
        self.arch_label.setText(info["arch"])
        self.uptime_label.setText(info["uptime"])