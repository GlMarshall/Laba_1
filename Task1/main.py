import sys
from PyQt6.QtWidgets import QApplication
from CalculationApp import CalculationApp


def main() -> None:
    app: QApplication = QApplication(sys.argv)
    window: CalculationApp = CalculationApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()