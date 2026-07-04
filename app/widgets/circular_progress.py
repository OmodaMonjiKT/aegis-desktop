from PySide6.QtWidgets import QWidget


class CircularProgress(QWidget):

    def __init__(self):
        super().__init__()

        self.value = 0

    def set_value(self, value):
        self.value = value
        self.update()