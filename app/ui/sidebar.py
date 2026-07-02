from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(220)

        layout = QVBoxLayout(self)

        # Logo
        logo = QLabel("🛡 Aegis")
        logo.setAlignment(Qt.AlignCenter)

        layout.addWidget(logo)

        # Menu Buttons
        self.dashboard_btn = QPushButton("🏠 Dashboard")
        self.monitor_btn = QPushButton("📊 Monitor")
        self.network_btn = QPushButton("🌐 Network")
        self.files_btn = QPushButton("📁 Files")
        self.settings_btn = QPushButton("⚙ Settings")

        layout.addWidget(self.dashboard_btn)
        layout.addWidget(self.monitor_btn)
        layout.addWidget(self.network_btn)
        layout.addWidget(self.files_btn)
        layout.addWidget(self.settings_btn)

        # Push everything to the top
        layout.addStretch()

    def set_active(self, button):
        buttons = [
            self.dashboard_btn,
            self.monitor_btn,
            self.network_btn,
            self.files_btn,
            self.settings_btn,
        ]

        for btn in buttons:
            btn.setStyleSheet("")

        button.setStyleSheet("""
            background-color: #2d89ef;
            color: white;
            border-radius: 5px;
            padding: 6px;
        """)