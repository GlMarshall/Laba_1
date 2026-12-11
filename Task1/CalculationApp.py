
from PyQt6.QtWidgets import (QHBoxLayout, QWidget, QVBoxLayout, QGridLayout, 
                             QLabel, QLineEdit, QFrame, QPushButton, QMessageBox)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QSize
from latex_renderer import render_latex_to_pixmap
from logic import calculate_z1, calculate_z2

class CalculationApp(QWidget):
    result1: QLineEdit
    result2: QLineEdit
    input_a: QLineEdit
    btn_calc: QPushButton
    btn_clear: QPushButton

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Calculation App")
        self.resize(600, 450)

        self.result1 = QLineEdit()
        self.result2 = QLineEdit()
        self.input_a = QLineEdit()
        self.btn_calc = QPushButton("Result")
        self.btn_clear = QPushButton("Clear")

        self.setup_ui()

    def setup_ui(self) -> None:
        main_layout: QVBoxLayout = QVBoxLayout()
        self.setLayout(main_layout)

        formulas_layout: QGridLayout = QGridLayout()

        formulas_layout.addWidget(QLabel("Calculate Formulas"), 0, 0)
        formulas_layout.addWidget(QLabel("Result:"), 0, 1)

        latex_1: str = r"z_1 = \frac{\sqrt{a + 4\sqrt[4]{a} + 4} - \sqrt{a - 4\sqrt[4]{a} + 4}}{4\sqrt[4]{a}}"
        label_1: QLabel = QLabel()
        pixmap_1: QPixmap = render_latex_to_pixmap(latex_1, fontsize=18)
        # scaled_pixmap_1 = pixmap_1.scaledToWidth(350, Qt.TransformationMode.SmoothTransformation)
        scaled_pixmap_1: QPixmap = pixmap_1.scaled(QSize(350, 70), 
                                          Qt.AspectRatioMode.KeepAspectRatio, 
                                          Qt.TransformationMode.SmoothTransformation)
        label_1.setPixmap(scaled_pixmap_1)
        formulas_layout.addWidget(label_1, 1, 0)
        self.result1.setReadOnly(True)
        formulas_layout.addWidget(self.result1, 1, 1)

        latex_2: str = r"z_2 = \frac{\sqrt{a} - 4}{(\sqrt[4]{a} - 2)(\sqrt[4]{a} + 2)}"
        label_2: QLabel = QLabel()
        pixmap_2: QPixmap = render_latex_to_pixmap(latex_2, fontsize=18)
        # scaled_pixmap_2 = pixmap_2.scaledToHeight(50, Qt.TransformationMode.SmoothTransformation)
        scaled_pixmap_2: QPixmap = pixmap_2.scaled(QSize(350, 70), 
                                                  Qt.AspectRatioMode.KeepAspectRatio, 
                                                  Qt.TransformationMode.SmoothTransformation)
        label_2.setPixmap(scaled_pixmap_2)
        formulas_layout.addWidget(label_2, 2, 0)
        self.result2.setReadOnly(True)
        formulas_layout.addWidget(self.result2, 2, 1)

        main_layout.addLayout(formulas_layout)

        line: QFrame = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        main_layout.addWidget(line)

        input_layout: QHBoxLayout = QHBoxLayout()
        input_layout.addWidget(QLabel("Enter a: "))
        self.input_a.setPlaceholderText("For Example, 81")
        input_layout.addWidget(self.input_a)
        main_layout.addLayout(input_layout)

        buttons_layout: QHBoxLayout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_calc)
        buttons_layout.addWidget(self.btn_clear)
        main_layout.addLayout(buttons_layout)

        main_layout.addStretch()

        self.btn_calc.clicked.connect(self.on_calculate_clicked)
        self.btn_clear.clicked.connect(self.on_clear_clicked)

    def on_calculate_clicked(self):
        text_a: str = self.input_a.text().strip()

        if not text_a:
            QMessageBox.warning(self, "Error", "Please, enter a number a")
            return

        try:
            a: float = float(text_a)

            z1: float = calculate_z1(a)
            z2: float = calculate_z2(a)

            self.result1.setText(f"{z1:.6f}")
            self.result2.setText(f"{z2:.6f}")
        except ValueError as e:
            QMessageBox.critical(self, "Entering Error", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Unknown Error", f"{e}")


    def on_clear_clicked(self):
        self.input_a.clear()
        self.result1.clear()
        self.result2.clear()
        self.input_a.setFocus()
