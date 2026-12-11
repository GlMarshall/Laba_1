from calculateApp import SalaryApp
from PyQt6.QtWidgets import QApplication
import sys

def main() -> None:
    app: QApplication = QApplication(sys.argv)
    window: SalaryApp = SalaryApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()