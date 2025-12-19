import re
import pandas as pd
from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import QFileDialog, QMessageBox, QLabel, QPushButton, QTextEdit, QVBoxLayout, QHBoxLayout
class Converter(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Atribut
        self.raw_path = None
        self.mapping_path = None
        self.dfs = {}
        self.mapping = {}

        # Widgets
        self.label_raw = QLabel("File Data Mentah: (belum dipilih)")
        self.btn_raw = QPushButton("Pilih File Raw")
        self.btn_raw.clicked.connect(self.select_raw_file)

        self.label_map = QLabel("Select Output Folder:")
        self.btn_map = QPushButton("Pilih Folder Output")
        self.btn_map.clicked.connect(self.select_output_folder)

        self.btn_convert = QPushButton("Konversi Nama Toko dan Simpan")
        self.btn_convert.clicked.connect(self.convert_and_save)

        # Log
        self.label_log = QLabel("Log Aplikasi:")
        self.log = QTextEdit()
        self.log.setReadOnly(True)

        # Layout
        top_row = QHBoxLayout()
        top_row.addWidget(self.btn_raw)
        top_row.addWidget(self.label_raw)

        mid_row = QHBoxLayout()
        mid_row.addWidget(self.btn_map)
        mid_row.addWidget(self.label_map)

        layout = QVBoxLayout(self)
        layout.addLayout(top_row)
        layout.addLayout(mid_row)
        layout.addWidget(self.btn_convert)
        layout.addWidget(self.label_log)
        layout.addWidget(self.log)

    def log_msg(self, text: str):
        self.log.append(text)
        QtCore.QCoreApplication.processEvents()

    def select_raw_file(self):
        fname, _ = QFileDialog.getOpenFileName(self, "Pilih file raw (Excel)", "", "Excel Files (*.xlsx *.xls)")
        if fname:
            self.raw_path = fname
            self.label_raw.setText(fname)
            self.log_msg(f"Dipilih file raw: {fname}")
            self.load_raw_file()

    def select_output_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Pilih folder output")
        if folder:
            self.output_folder = folder
            self.log_msg(f"Dipilih folder output: {folder}")

    def load_raw_file(self):
        try:
            sheets = ["Penjualan FO", "Penjualan SM", "Penjualan 4W"]
            self.dfs = {}
            for s in sheets:
                df = pd.read_excel(self.raw_path, sheet_name=s)
                self.dfs[s] = df
                self.log_msg(f"Sheet '{s}' dibaca: {len(df)} baris")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal membaca file raw: {e}")
            self.log_msg(f"Error membaca raw: {e}")

   
    def normalize(self, s):
        if pd.isna(s):
            return s
        return ' '.join(str(s).strip().lower().split())

    def convert_and_save(self):
        if not self.raw_path:
            QMessageBox.warning(self, "Peringatan", "Silakan pilih file raw terlebih dahulu.")
            return

        if not self.dfs:
            self.load_raw_file()
            if not self.dfs:
                return

        # Ambil semua nama unik dari sheet yang ada
        all_names_series = pd.concat([
            df['Nama Toko'] for df in self.dfs.values() if 'Nama Toko' in df.columns
        ], ignore_index=True).dropna().drop_duplicates().reset_index(drop=True)

        all_norm = all_names_series.apply(self.normalize)

        # gunakan mapping jika tersedia (sudah dinormalisasi saat load)
        mapping_norm = {k: v for k, v in self.mapping.items()} if self.mapping else {}

        # mulai indeks jika perlu generate baru
        next_idx = 1
        if mapping_norm:
            nums = [int(re.sub(r"\D", "", v)) for v in mapping_norm.values() if re.sub(r"\D", "", v).isdigit()]
            if nums:
                next_idx = max(nums) + 1

        generated = {}
        for name, norm in zip(all_names_series, all_norm):
            if pd.isna(norm):
                continue
            if norm in mapping_norm:
                continue
            if norm not in generated:
                generated[norm] = f"T{next_idx:04d}"
                next_idx += 1

        final_mapping = mapping_norm.copy()
        final_mapping.update(generated)

        # terapkan mapping ke setiap sheet
        for key, df in self.dfs.items():
            if 'Nama Toko' not in df.columns:
                QMessageBox.warning(self, "Peringatan", f"Sheet '{key}' tidak berisi kolom 'Nama Toko'. Lewati.")
                self.log_msg(f"Sheet {key} tidak memiliki 'Nama Toko', dilewati.")
                continue
            df['Nama_norm'] = df['Nama Toko'].apply(self.normalize)
            df['ID Toko'] = df['Nama_norm'].map(final_mapping)
            df['ID Toko'] = df['ID Toko'].fillna('UNKNOWN')
            df.drop(columns=['Nama Toko', 'Nama_norm'], inplace=True, errors='ignore')
            self.log_msg(f"Sheet {key}: ID Toko ditambahkan")

        # Buat DataFrame mapping dengan nama yang bisa dibaca
        orig_map = {self.normalize(n): n for n in all_names_series}
        mapping_df = pd.DataFrame([(k, v) for k, v in final_mapping.items()], columns=['Nama_norm', 'ID Toko'])
        mapping_df['Nama Toko'] = mapping_df['Nama_norm'].map(orig_map).fillna(mapping_df['Nama_norm'])
        mapping_df = mapping_df[['Nama Toko', 'ID Toko']]
        mapping_df.to_excel(f"{self.output_folder}/id_toko.xlsx", index=False)
        self.log_msg(f"Mapping tersimpan: {self.output_folder}/id_toko.xlsx")

        outpath = f"{self.output_folder}/penjualan_converted.xlsx"
        try:
            with pd.ExcelWriter(outpath) as w:
                for sheet_name, df in self.dfs.items():
                    df.to_excel(w, sheet_name=sheet_name, index=False)
            self.log_msg(f"Hasil tersimpan: {outpath}")
            QMessageBox.information(self, "Sukses", f"Konversi selesai dan file disimpan di {outpath}.")
            self.log_msg("Selesai.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan file hasil: {e}")
            self.log_msg(f"Error menyimpan: {e}")
