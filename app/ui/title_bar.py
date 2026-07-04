from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class TitleBar(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()
        self.update_network(down=0, up=0)  # Initialize with 0 speeds

    def setup_ui(self):

        self.setFixedHeight(45)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)

        self.title = QLabel("Aegis Desktop")

        self.net_label = QLabel("↓0.0 KB/s ↑0.0 KB/s")

        layout.addWidget(self.title)
        layout.addStretch()
        layout.addWidget(self.net_label)

    def update_network(self, down, up):
        self.net_label.setText(f"↓{down:.1f} KB/s ↑{up:.1f} KB/s")