from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
)

# ui folder
from app.ui.title_bar import TitleBar
from app.ui.sidebar import Sidebar

# page folder
from app.pages.dashboard_page import DashboardPage
from app.pages.monitor_page import MonitorPage
from app.pages.network_page import NetworkPage
from app.pages.files_page import FilesPage
from app.pages.settings_page import SettingsPage
from app.services.system_service import SystemService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.service = SystemService()
        self.setup_window()
        self.setup_ui()
        self.connect_signals()

    def setup_window(self):
        self.setWindowTitle("Aegis Desktop")
        self.resize(1300, 800)

    def setup_ui(self):
        # Main Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main Vertical Layout
        self.main_layout = QVBoxLayout(central_widget)

        # Title Bar
        self.title_bar = TitleBar()
        self.main_layout.addWidget(self.title_bar)

        # Content Layout
        self.content_layout = QHBoxLayout()
        self.main_layout.addLayout(self.content_layout)

        # Sidebar
        self.sidebar = Sidebar()
        self.content_layout.addWidget(self.sidebar)
          # Initialize the service here

        # Stacked Widget for Pages
        self.stack = QStackedWidget()


        self.dashboard_page = DashboardPage(self.service)
        self.monitor_page = MonitorPage()
        self.network_page = NetworkPage()
        self.files_page = FilesPage()
        self.settings_page = SettingsPage()

        self.stack.addWidget(self.dashboard_page)
        self.stack.addWidget(self.monitor_page)
        self.stack.addWidget(self.network_page)
        self.stack.addWidget(self.files_page)
        self.stack.addWidget(self.settings_page)

        self.content_layout.addWidget(self.stack)


    def connect_signals(self):

        self.sidebar.dashboard_btn.clicked.connect(
            lambda: self.change_page(0, self.sidebar.dashboard_btn)
        )

        self.sidebar.monitor_btn.clicked.connect(
            lambda: self.change_page(1, self.sidebar.monitor_btn)
        )

        self.sidebar.network_btn.clicked.connect(
            lambda: self.change_page(2, self.sidebar.network_btn)
        )

        self.sidebar.files_btn.clicked.connect(
            lambda: self.change_page(3, self.sidebar.files_btn)
        )

        self.sidebar.settings_btn.clicked.connect(
            lambda: self.change_page(4, self.sidebar.settings_btn)
        )

    def change_page(self, index, button):
        self.stack.setCurrentIndex(index)
        self.sidebar.set_active(button)