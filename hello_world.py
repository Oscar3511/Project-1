import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QPushButton, QLabel, QDialog, QDialogButtonBox)
from PyQt5.QtCore import Qt


class HelloDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Hello World")
        self.setModal(True)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        # Hello World label
        hello_label = QLabel("Hello World")
        hello_label.setAlignment(Qt.AlignCenter)
        hello_label.setStyleSheet("font-size: 50px; margin: 50px;")
        layout.addWidget(hello_label)

        # OK button
        button_box = QDialogButtonBox(QDialogButtonBox.Ok)
        button_box.accepted.connect(self.accept)
        layout.addWidget(button_box)


class HelloApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Hello App')
        self.setGeometry(1000, 1000, 500, 500)

        #self.setStyleSheet("background-color: #6fdcf7;" )

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout
        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignCenter)

        # Hello button
        self.hello_button = QPushButton("Hello")
        self.hello_button.setFixedSize(100, 50)
        self.hello_button.clicked.connect(self.show_hello_dialog)
        layout.addWidget(self.hello_button)

    def show_hello_dialog(self):
        dialog = HelloDialog(self)
        dialog.exec_()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = HelloApp()
    window.show()
    sys.exit(app.exec_())