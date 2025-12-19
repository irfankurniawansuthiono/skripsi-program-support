from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QFrame, QScrollArea
from PySide6.QtGui import QIcon
import shutil
from pathlib import Path
from PySide6.QtWidgets import QMessageBox
class TutorialWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)

        title = QLabel("Panduan Penggunaan Aplikasi")
        title.setStyleSheet("color: #C09464; font-size: 22px; font-weight: bold; margin-bottom: 10px;")
        main_layout.addWidget(title)

        steps_container = QVBoxLayout()
        steps_container.setSpacing(15)

        steps = [
            ("1", "Pilih File Data Mentah", "Klik tombol 'Pilih File Raw' untuk mengimpor file Excel (.xlsx) yang ingin dikonversi. sesuai dengan format yang disediakan dibawah ini."),
            ("2", "Tentukan Lokasi Penyimpanan", "Klik tombol 'Pilih Folder Output' untuk menentukan di mana file hasil konversi akan disimpan."),
            ("3", "Eksekusi Konversi", "Klik tombol 'Konversi Nama Toko dan Simpan'. Sistem akan memproses privasi data dan menyimpan file baru secara otomatis.")
        ]

        for num, header, desc in steps:
            steps_container.addWidget(self.create_step_card(num, header, desc))

        main_layout.addLayout(steps_container)
        main_layout.addStretch()
    

    def create_step_card(self, number, title_text, description_text):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #2d2d2d;
                border-radius: 10px;
                border: 1px solid #3d3d3d;
            }
        """)
        card_layout = QHBoxLayout(card)
        card_layout.setContentsMargins(15, 15, 15, 15)
        card_layout.setSpacing(20)

        num_label = QLabel(number)
        num_label.setFixedSize(40, 40)
        num_label.setAlignment(QtCore.Qt.AlignCenter)
        num_label.setStyleSheet("""
            background-color: #C09464;
            color: white;
            font-size: 18px;
            font-weight: bold;
            border-radius: 20px;
        """)

        text_container = QVBoxLayout()
        
        header = QLabel(title_text)
        header.setStyleSheet("color: white; font-size: 15px; font-weight: bold; border: none;")
        
        desc = QLabel(description_text)
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #bbbbbb; font-size: 12px; border: none; line-height: 140%;")

        text_container.addWidget(header)
        text_container.addWidget(desc)
        # khusus index 0 tambahkan download button
        if number == "1":
            download_btn = QtWidgets.QPushButton("Unduh Template")
            download_btn.setIcon(QIcon("assets/icons/Download.png"))
            download_btn.clicked.connect(self.download_template)
            download_btn.setCursor(QtCore.Qt.PointingHandCursor)
            download_btn.setStyleSheet("""
                QPushButton {
                    background-color: #C09464;
                    color: white;
                    font-size: 12px;
                    padding: 5px 10px;
                    border: none;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #b38f5f;
                }
            """)
            text_container.addWidget(download_btn)

        
        
        card_layout.addWidget(num_label)
        card_layout.addLayout(text_container)
        card_layout.addStretch()

        return card


    def download_template(self):
        source_path = os.path.join(os.getcwd(), "assets/template/1.0.0/example_data.xlsx")
        
        downloads_path = str(Path.home() / "Downloads")
        destination_file = os.path.join(downloads_path, "example_data_template.xlsx")

        if not os.path.exists(source_path):
            QMessageBox.critical(self, "Error", "File sumber tidak ditemukan di folder assets!")
            return

        try:
            shutil.copy2(source_path, destination_file)
            
            QMessageBox.information(
                self, 
                "Berhasil", 
                f"Template berhasil dipindahkan ke:\n{destination_file}"
            )
            
            import os
            os.startfile(downloads_path) 
            
        except Exception as e:
            QMessageBox.warning(self, "Gagal", f"Gagal memindahkan file: {str(e)}")