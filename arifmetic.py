import sys

from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QHBoxLayout, QVBoxLayout, QComboBox, QLabel

from PyQt6.QtGui import QIntValidator

from fractions import Fraction

def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)

class Fractions_arifmetic(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Калькулятор дробей')
        self.numerator1 = QLineEdit()
        self.denumirator1 = QLineEdit()
        self.numerator2 = QLineEdit()
        self.denumirator2 = QLineEdit()
        self.button = QPushButton('=')
        self.oper = QComboBox()
        self.oper.addItems(['+', '-', '*', '/'])
        self.label1 = QLabel()
        self.label2 = QLabel()
        self.numerator1.setValidator(QIntValidator())
        layout = QHBoxLayout()
        layout2 = QVBoxLayout()
        layout3 = QVBoxLayout()
        layout4 = QVBoxLayout()
        layout2.addWidget(self.numerator1)
        layout2.addWidget(self.denumirator1)
        layout3.addWidget(self.numerator2)
        layout3.addWidget(self.denumirator2)
        layout.addLayout(layout2)
        layout.addWidget(self.oper)
        layout.addLayout(layout3)
        layout.addWidget(self.button)
        layout4.addWidget(self.label1)
        layout4.addWidget(self.label2)
        layout.addLayout(layout4)
        self.setLayout(layout)
        self.button.clicked.connect(self.arifmet)
    
    def arifmet(self):
        c = self.oper.currentText()
        if c == '+':
            rezult = Fraction(numerator=int(self.numerator1.text()), denominator=int(self.denumirator1.text())) + Fraction(numerator = int(self.numerator2.text()), denominator=int(self.denumirator2.text()))
        elif c == '-':
            rezult = Fraction(numerator=int(self.numerator1.text()), denominator=int(self.denumirator1.text())) - Fraction(numerator=int(self.numerator2.text()), denominator=sint(self.denumirator2.text()))
        elif c == '/':
            rezult = Fraction(numerator=int(self.numerator1.text()), denominator=int(self.denumirator1.text())) / Fraction(numerator=int(self.numerator2.text()), denominator=int(self.denumirator2.text()))
        elif c == '*':
            rezult = Fraction(numerator=int(self.numerator1.text()), denominator=int(self.denumirator1.text())) * Fraction(numerator=int(self.numerator1.text()), denominator=int(self.denumirator2.text()))
        str1 = str(rezult.numerator)
        str2 = str(rezult.denominator)
        self.label1.setText(str1)
        self.label2.setText(str2)

app = QApplication(sys.argv)
window = Fractions_arifmetic()
window.show()
sys.exit(app.exec())
        
            




