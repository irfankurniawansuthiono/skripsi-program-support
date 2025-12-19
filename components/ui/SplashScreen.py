from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import  QLabel, QVBoxLayout
from PySide6.QtGui import QIcon
class SplashScreen(QtWidgets.QWidget):
    finished = QtCore.Signal()
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(500, 300)
        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint |
            QtCore.Qt.WindowStaysOnTopHint
        )
        self.setStyleSheet("background-color: #f2f2f2;")

        # Center window
        self.center()

        # Logo
        logo = QLabel(self)
        logo.setPixmap(QIcon("assets/img/ss_logo.png").pixmap(200, 120))
        logo.setAlignment(QtCore.Qt.AlignCenter)

        # Loading text
        self.label = QLabel("Memuat aplikasi...")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 16px; color: #333333;")
        # Progress bar
        self.progress = QtWidgets.QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        self.progress.setStyleSheet("color: #333333;")

        self.credit_app = QLabel(
    "Aplikasi pendukung skripsi untuk menjaga privasi data nama toko."
)

        self.credit_app.setAlignment(QtCore.Qt.AlignCenter)
        self.credit_app.setStyleSheet("font-size: 12px; color: #333333;")

        # Layout
        layout = QVBoxLayout(self)
        layout.addStretch()
        layout.addWidget(logo)
        layout.addSpacing(15)
        layout.addWidget(self.label)
        layout.addWidget(self.progress)
        layout.addStretch()
        layout.addWidget(self.credit_app)

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_progress)
        self.timer.start(40)

    def center(self):
        screen = QtWidgets.QApplication.primaryScreen().availableGeometry()
        self.move(
            screen.center() - self.rect().center()
        )

    def update_progress(self):
        value = self.progress.value() + 1
        self.progress.setValue(value)

        if value >= 100:
            self.timer.stop()
            self.finished.emit()
            self.close()

