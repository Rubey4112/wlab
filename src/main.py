import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel)

from layout_colorwidget import Color

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        main_layout = QVBoxLayout()

        top_layout = QHBoxLayout()
        top_layout.addWidget(QPushButton("GO"))
        top_layout.addWidget(QLabel("PLACEHOLDER"))

        middle_layout = QHBoxLayout()
        middle_layout.addWidget(Color("red"))

        bottom_layout = QHBoxLayout()
        bottom_layout.addWidget(Color("blue"))

        main_layout.addLayout(top_layout)
        main_layout.addLayout(middle_layout)
        main_layout.addLayout(bottom_layout)

        widget = QWidget()
        widget.setLayout(main_layout)
        self.setCentralWidget(widget)

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()