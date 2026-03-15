# NIM 	: F1D02410124
# Nama	: Muhammad Fathan Abdullah
# Kelas : 4D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Konversi Suhu")
        self.setFixedWidth(450)
        self.setStyleSheet("background-color: #f5f5f5;")

        # Main layout
        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Header
        header = QLabel("KONVERSI SUHU")
        header.setStyleSheet("""
            background-color: #2196f3;
            color: white;
            padding: 12px;
            border-radius: 4px;
            font-weight: bold;
            font-size: 14px;
        """)
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)

        # Label input
        label_input = QLabel("Masukkan Suhu (Celsius):")
        label_input.setStyleSheet("font-size: 13px; color: #333;")
        layout.addWidget(label_input)

        # Input field
        self.input_suhu = QLineEdit()
        self.input_suhu.setPlaceholderText("Masukkan suhu Celsius")
        self.input_suhu.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: #e8f5e9;
                font-size: 13px;
            }
        """)
        layout.addWidget(self.input_suhu)

        # Buttons layout
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        btn_f = QPushButton("Fahrenhet")
        btn_f.setStyleSheet("""
            QPushButton {
                background-color: #2196f3;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1976d2;
            }
        """)
        btn_f.clicked.connect(self.ke_fahrenheit)

        btn_k = QPushButton("Kelvin")
        btn_k.setStyleSheet("""
            QPushButton {
                background-color: #2196f3;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1976d2;
            }
        """)
        btn_k.clicked.connect(self.ke_kelvin)

        btn_r = QPushButton("Reamur")
        btn_r.setStyleSheet("""
            QPushButton {
                background-color: #2196f3;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1976d2;
            }
        """)
        btn_r.clicked.connect(self.ke_reamur)

        btn_layout.addWidget(btn_f)
        btn_layout.addWidget(btn_k)
        btn_layout.addWidget(btn_r)
        layout.addLayout(btn_layout)

        # Result label
        self.hasil = QLabel("Hasil Konversi:")
        self.hasil.setStyleSheet("""
            background-color: #e3f2fd;
            color: #1565c0;
            padding: 15px;
            border-radius: 4px;
            border-left: 4px solid #2196f3;
            font-size: 13px;
            min-height: 40px;
        """)
        self.hasil.setAlignment(Qt.AlignTop)
        self.hasil.setWordWrap(True)
        layout.addWidget(self.hasil)

        layout.addStretch()

        self.setLayout(layout)

    def ambil_input(self):
        try:
            return float(self.input_suhu.text())
        except:
            QMessageBox.warning(self, "Error", "Input harus angka!")
            return None

    def ke_fahrenheit(self):
        c = self.ambil_input()
        if c is not None:
            hasil = (c * 9/5) + 32
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Fahrenheit")

    def ke_kelvin(self):
        c = self.ambil_input()
        if c is not None:
            hasil = c + 273.15
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Kelvin")

    def ke_reamur(self):
        c = self.ambil_input()
        if c is not None:
            hasil = c * 4/5
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Reamur")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KonversiSuhu()
    window.show()
    sys.exit(app.exec())