from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QGridLayout, 
                             QLineEdit, QFrame, QHBoxLayout, QPushButton, QMessageBox)
from logic import calculate_salary

class SalaryApp(QWidget):
    input_fot0: QLineEdit
    input_k_plan: QLineEdit
    input_mrot: QLineEdit
    result_fot: QLineEdit
    result_vstr: QLineEdit
    result_y: QLineEdit
    btn_calc: QPushButton
    btn_clear: QPushButton

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Расчет ФОТ и страховых взносов (МСП)")
        self.resize(500, 400)

        self.input_fot0 = QLineEdit()
        self.input_k_plan = QLineEdit()
        self.input_mrot = QLineEdit()
        self.result_fot = QLineEdit()
        self.result_vstr = QLineEdit()
        self.result_y = QLineEdit()
        self.btn_calc = QPushButton("Рассчитать")
        self.btn_clear = QPushButton("Очистить")

        self.setup_ui()

    def setup_ui(self) -> None:
        main_layout: QVBoxLayout = QVBoxLayout()
        self.setLayout(main_layout)


        title: QLabel = QLabel("Расчет Фонда оплаты труда")
        main_layout.addWidget(title)

        input_grid: QGridLayout = QGridLayout()
        input_grid.addWidget(QLabel("Окладная часть (FOT_0):"), 0, 0)
        self.input_fot0.setPlaceholderText("Например: 100000")
        input_grid.addWidget(self.input_fot0, 0, 1)

        input_grid.addWidget(QLabel("Коэфициент плана (К_план):"), 1, 0)
        self.input_k_plan.setPlaceholderText("Например: 1.2")
        input_grid.addWidget(self.input_k_plan, 1, 1)

        input_grid.addWidget(QLabel("МРОТ:"), 2, 0)
        self.input_mrot.setPlaceholderText("Например: 22440")
        input_grid.addWidget(self.input_mrot, 2, 1)

        main_layout.addLayout(input_grid)

        line: QFrame = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        main_layout.addWidget(line)

        output_grid: QGridLayout = QGridLayout()

        output_grid.addWidget(QLabel("Итоговый ФОТ:"), 0, 0)
        self.result_fot.setReadOnly(True)
        output_grid.addWidget(self.result_fot, 0, 1)

        output_grid.addWidget(QLabel("Страховые Взносы (V_стр):"), 1, 0)
        self.result_vstr.setReadOnly(True)
        output_grid.addWidget(self.result_vstr, 1, 1)

        output_grid.addWidget(QLabel("Общие затраты (Y):"), 2, 0)
        self.result_y.setReadOnly(True)
        output_grid.addWidget(self.result_y, 2, 1)

        main_layout.addLayout(output_grid)

        buttons_layout: QHBoxLayout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_calc)
        buttons_layout.addWidget(self.btn_clear)
        main_layout.addLayout(buttons_layout)

        main_layout.addStretch()

        self.btn_calc.clicked.connect(self.on_calculate_clicked)
        self.btn_clear.clicked.connect(self.on_clear_clicked)

    def on_calculate_clicked(self) -> None:
        fot0_text: str = self.input_fot0.text().strip().replace(',', '.')
        k_plan_text: str = self.input_k_plan.text().strip().replace(',', '.')
        mrot_text: str = self.input_mrot.text().strip().replace(',', '.')

        if not fot0_text or not k_plan_text or not mrot_text:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return
        try:
            fot0: float = float(fot0_text)
            k_plan: float = float(k_plan_text)
            mrot: float = float(mrot_text)

            fot, v_str, y = calculate_salary(fot0, k_plan, mrot)

            self.result_fot.setText(f"{fot:.2f} руб")
            self.result_vstr.setText(f"{v_str:.2f} руб")
            self.result_y.setText(f"{y:.2f} руб")
        except ValueError as e:
            QMessageBox.critical(self, "Ошибка ввода", f"Проверьте введенные данные.\n{e}")
        except Exception as e:
            QMessageBox.critical(self, "Неизвестная ошибка", str(e))

    def on_clear_clicked(self) -> None:
        self.input_mrot.clear()
        self.input_k_plan.clear()
        self.input_fot0.clear()
        self.result_y.clear()
        self.result_vstr.clear()
        self.result_fot.clear()
        self.input_fot0.setFocus()