from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import QLabel, QVBoxLayout, QFormLayout, QFrame
from PySide6.QtGui import QIcon, QPixmap

class CreditWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Layout Utama
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)

        self.image = QLabel()
        pixmap = QPixmap("assets/credit/creator.webp")

        self.image.setPixmap(pixmap.scaled(200, 200, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))
        self.image.setAlignment(QtCore.Qt.AlignCenter)
        self.image.setStyleSheet("""
            QLabel {
                border: 2px solid #3d3d3d;
                border-radius: 10px;
                padding: 5px;
                background-color: #2d2d2d;
            }
        """)

        self.desc_label = QLabel(
            "Aplikasi ini digunakan sebagai program pendukung skripsi\n"
            "untuk menjaga privasi data nama toko perusahaan."
        )
        self.desc_label.setAlignment(QtCore.Qt.AlignCenter)
        self.desc_label.setStyleSheet("color: #bbbbbb; font-size: 13px; font-style: italic;")

        
        form_container = QFrame()
        form_container.setStyleSheet("background-color: #2d2d2d; border-radius: 8px; padding: 10px;")
        
        form_layout = QFormLayout(form_container)
        form_layout.setHorizontalSpacing(20)
        form_layout.setVerticalSpacing(10)
        form_layout.setContentsMargins(20, 10, 20, 10)

        # Style untuk Label Form
        label_style = "color: #3498db; font-weight: bold; font-size: 14px; border: none;"
        value_style = "color: white; font-size: 14px; border: none;"

        name_label = QLabel("Nama:")
        name_label.setStyleSheet(label_style)
        name_val = QLabel("Irfan Kurniawan Suthiono")
        name_val.setStyleSheet(value_style)

        nim_label = QLabel("NIM:")
        nim_label.setStyleSheet(label_style)
        nim_val = QLabel("22101152630330")
        nim_val.setStyleSheet(value_style)

        form_layout.addRow(name_label, name_val)
        form_layout.addRow(nim_label, nim_val)

        # Menyusun semuanya ke layout utama
        main_layout.addStretch()
        main_layout.addWidget(self.image, alignment=QtCore.Qt.AlignCenter)
        main_layout.addWidget(self.desc_label, alignment=QtCore.Qt.AlignCenter)
        main_layout.addWidget(form_container, alignment=QtCore.Qt.AlignCenter)
        main_layout.addStretch()

        # Label Copyright di bawah
        footer = QLabel("© 2025 Irfan Kurniawan - Teknik Informatika")
        footer.setStyleSheet("color: #555555; font-size: 11px;")
        main_layout.addWidget(footer, alignment=QtCore.Qt.AlignCenter)