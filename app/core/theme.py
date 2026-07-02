from pathlib import Path


class ThemeManager:

    def __init__(self):
        self.qss_path = Path("app/resources/qss")

    def load_stylesheet(self):

        stylesheet = ""

        files = [
            "main.qss",
            "titlebar.qss",
            "sidebar.qss",
            "buttons.qss",
        ]

        for file in files:
            path = self.qss_path / file

            if path.exists():
                stylesheet += path.read_text(encoding="utf-8")
                stylesheet += "\n"

        return stylesheet