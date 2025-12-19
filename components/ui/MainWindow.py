from PySide6 import QtWidgets
from PySide6.QtWidgets import QHBoxLayout, QListWidget, QStackedWidget, QListWidgetItem
from PySide6.QtGui import QIcon

from components.ui.MainWindowTabs.Converter import Converter
from components.ui.MainWindowTabs.Credit import CreditWidget
from components.ui.MainWindowTabs.Tutorial import TutorialWidget



class MainWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Program Konversi Nama Toko")
        self.setWindowIcon(QIcon("assets/img/ss_logo.png"))
        self.resize(1000, 600)

        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(180)
        self.sidebar.setStyleSheet("""
            QListWidget {
                background-color: #1e1e1e;
                border: none;
                color: #bbbbbb;
                font-size: 14px;
                outline: none;
            }
            QListWidget::item {
                padding: 15px;
                border-left: 4px solid transparent;
            }
            QListWidget::item:selected {
                background-color: #2d2d2d;
                color: white;
                border-left: 4px solid #C09464;
            }
        """)

        self.content_area = QStackedWidget()
        self.content_area.setStyleSheet("background-color: #252526;")

        self.main_layout.addWidget(self.sidebar)
        self.main_layout.addWidget(self.content_area)

        self.setup_pages()

        self.sidebar.currentRowChanged.connect(self.content_area.setCurrentIndex)
        self.sidebar.setCurrentRow(0)

    def setup_pages(self):
        self.page_converter = Converter()
        self.content_area.addWidget(self.page_converter)
        self.add_sidebar_item("Konversi Data", "assets/icons/Convert.png")

        self.page_tutorial = TutorialWidget()
        self.content_area.addWidget(self.page_tutorial)
        self.add_sidebar_item("Tutorial", "assets/icons/Tutorial.png")

        self.page_credit = CreditWidget()
        self.content_area.addWidget(self.page_credit)
        self.add_sidebar_item("Credit", "assets/icons/Credit.png")

    def add_sidebar_item(self, label, icon_path=None):
        item = QListWidgetItem(label)
        if icon_path:
            item.setIcon(QIcon(icon_path))
        self.sidebar.addItem(item)

