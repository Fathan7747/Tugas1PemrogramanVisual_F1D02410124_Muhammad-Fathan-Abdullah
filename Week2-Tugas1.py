# NIM 	: F1D02410124
# Nama	: Muhammad Fathan Abdullah
# Kelas : 4D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QComboBox, QVBoxLayout, QHBoxLayout,
    QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class BiodataForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedWidth(420)
        self.setStyleSheet("background-color: #f5f5f5;")

        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(20, 20, 20, 20)

        # Nama
        self.label_nama = QLabel("Nama Lengkap:")
        self.input_nama = QLineEdit()
        self.input_nama.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 2px solid #90ee90;
                border-radius: 4px;
                background-color: #e8f5e9;
                font-size: 13px;
            }
        """)
        self.input_nama.setText("Masukkan Nama")

        # NIM
        self.label_nim = QLabel("NIM:")
        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")
        self.input_nim.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 2px solid #90ee90;
                border-radius: 4px;
                background-color: #e8f5e9;
                font-size: 13px;
            }
        """)
        self.input_nim.setText("Masukkan NIM")

        # Kelas
        self.label_kelas = QLabel("Kelas:")
        self.input_kelas = QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: TI-2A")
        self.input_kelas.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 2px solid #90ee90;
                border-radius: 4px;
                background-color: #e8f5e9;
                font-size: 13px;
            }
        """)
        self.input_kelas.setText("Contoh: TI-2A")

        # Jenis Kelamin
        self.label_jk = QLabel("Jenis Kelamin:")
        self.combo_jk = QComboBox()
        self.combo_jk.addItems(["Laki-laki", "Perempuan"])
        self.combo_jk.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: white;
                font-size: 13px;
            }
        """)
        self.combo_jk.setCurrentIndex(0)

        # Tombol
        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_tampil.setStyleSheet("""
            QPushButton {
                background-color: #1e88e5;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1565c0;
            }
        """)

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet("""
            QPushButton {
                background-color: #999999;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #777777;
            }
        """)

        tombol_layout = QHBoxLayout()
        tombol_layout.addWidget(self.btn_tampil)
        tombol_layout.addWidget(self.btn_reset)

        # Output
        self.output = QLabel("DATA BIODATA")
        self.output.setStyleSheet("""
            background-color: #cfe5d1;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #4caf50;
            font-size: 13px;
            color: #2d5016;
        """)
        self.output.setAlignment(Qt.AlignTop)

        # Masukkan ke layout
        layout.addWidget(self.label_nama)
        layout.addWidget(self.input_nama)

        layout.addWidget(self.label_nim)
        layout.addWidget(self.input_nim)

        layout.addWidget(self.label_kelas)
        layout.addWidget(self.input_kelas)

        layout.addWidget(self.label_jk)
        layout.addWidget(self.combo_jk)

        layout.addLayout(tombol_layout)

        layout.addWidget(self.output)

        self.setLayout(layout)

        # Event tombol
        self.btn_tampil.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_form)

    def tampilkan_data(self):
        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        jk = self.combo_jk.currentText()

        # Validasi
        if nama == "" or nim == "" or kelas == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        hasil = f"""DATA BIODATA

Nama: {nama}
NIM: {nim}
Kelas: {kelas}
Jenis Kelamin: {jk}"""

        self.output.setText(hasil)

    def reset_form(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_jk.setCurrentIndex(0)
        self.output.setText("DATA BIODATA")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BiodataForm()
    window.show()
    sys.exit(app.exec())