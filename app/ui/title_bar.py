from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class TitleBar(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setFixedHeight(50)

        layout = QHBoxLayout(self)

        title = QLabel("Aegis Desktop")

        title.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)