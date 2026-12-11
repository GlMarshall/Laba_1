from calculateApp import SalaryApp
from PyQt6.QtWidgets import QApplication
import sys

def main():
    app = QApplication(sys.argv)
    window = SalaryApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()