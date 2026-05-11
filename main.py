import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox


class GradeCalculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Grade Calculator")
        self.setFixedSize(320, 320)

        layout = QVBoxLayout()

        # Inputs
        self.g1 = QLineEdit()
        self.g1.setPlaceholderText("Enter Grade 1")

        self.g2 = QLineEdit()
        self.g2.setPlaceholderText("Enter Grade 2")

        self.g3 = QLineEdit()
        self.g3.setPlaceholderText("Enter Grade 3")

        # Button
        self.button = QPushButton("Calculate Grade")
        self.button.clicked.connect(self.calculate)

        # Output
        self.avg_label = QLabel("Average: ")
        self.letter_label = QLabel("Letter Grade: ")

        # Add widgets
        layout.addWidget(self.g1)
        layout.addWidget(self.g2)
        layout.addWidget(self.g3)
        layout.addWidget(self.button)
        layout.addWidget(self.avg_label)
        layout.addWidget(self.letter_label)

        self.setLayout(layout)

        # 🎨 Styling (fixed colors)
        self.setStyleSheet("""
            QWidget {
                background-color: #99ccff;
                color: black;
                font-size: 14px;
            }

            QPushButton {
                background-color: #ff4da6;
                color: black;
                padding: 10px;
                border-radius: 10px;
                font-weight: bold;
            }

            QLineEdit {
                background-color: white;
                border: 2px solid #3399ff;
                padding: 6px;
                color: black;
            }

            QLabel {
                color: black;
                font-size: 14px;
            }
        """)

    def calculate(self):
        try:
            g1 = float(self.g1.text())
            g2 = float(self.g2.text())
            g3 = float(self.g3.text())

            avg = (g1 + g2 + g3) / 3
            avg = round(avg, 2)

            if avg >= 90:
                letter = "A"
            elif avg >= 80:
                letter = "B"
            elif avg >= 70:
                letter = "C"
            elif avg >= 60:
                letter = "D"
            else:
                letter = "F"

            self.avg_label.setText(f"Average: {avg}")
            self.letter_label.setText(f"Letter Grade: {letter}")

        except ValueError:
            QMessageBox.warning(self, "Error", "Please enter valid numbers only!")


app = QApplication(sys.argv)
window = GradeCalculator()
window.show()
sys.exit(app.exec())