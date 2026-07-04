from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class InfoCard(QWidget):
    def __init__(self, title, value="0"):
        super().__init__()

        self.title = QLabel(title)
        self.value = QLabel(value)

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)

        self.title.setAlignment(Qt.AlignCenter)
        self.value.setAlignment(Qt.AlignCenter)

        self.layout = layout

        layout.addWidget(self.title)
        layout.addWidget(self.value)

    def set_value(self, value):
        self.value.setText(str(value))

    def set_color(self, color):
        self.value.setStyleSheet(f"""
            color: {color};
            font-size: 24px;
            font-weight: bold;
        """)