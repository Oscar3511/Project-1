import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QListWidget, QLabel, QLineEdit,
                             QPushButton, QMessageBox, QListWidgetItem)
from PyQt5.QtCore import Qt


class ChoiceItem:
    def __init__(self, text, weight=1):
        self.text = text
        self.weight = weight

    def __str__(self):
        return f"{self.text} ({self.weight})"


class IndecisionMachine(QMainWindow):
    def __init__(self):
        super().__init__()
        self.choices = []
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Indecision Machine')
        self.setGeometry(100, 100, 500, 400)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QVBoxLayout(central_widget)

        # Title
        title = QLabel("MAKE A CHOICE!")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(title)

        # Choices list
        layout.addWidget(QLabel("Choices"))
        self.choices_list = QListWidget()
        layout.addWidget(self.choices_list)

        # Option input area
        option_layout = QHBoxLayout()
        option_layout.addWidget(QLabel("Option:"))

        self.option_input = QLineEdit()
        option_layout.addWidget(self.option_input)

        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText("Weight")
        self.weight_input.setFixedWidth(60)
        option_layout.addWidget(self.weight_input)

        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(self.add_option)
        option_layout.addWidget(self.add_button)

        self.remove_button = QPushButton("Remove")
        self.remove_button.clicked.connect(self.remove_option)
        option_layout.addWidget(self.remove_button)

        layout.addLayout(option_layout)

        # Decide button
        self.decide_button = QPushButton("Decide")
        self.decide_button.clicked.connect(self.decide)
        layout.addWidget(self.decide_button)

        # Add some sample choices
        self.add_sample_choices()

    def add_sample_choices(self):
        sample_choices = [
            ("Take out the trash", 1),
            ("Play video games", 5),
            ("Work on 3390 Project", 10),
            ("Sleep", 2)
        ]

        for text, weight in sample_choices:
            choice = ChoiceItem(text, weight)
            self.choices.append(choice)
            self.choices_list.addItem(str(choice))

    def add_option(self):
        option_text = self.option_input.text().strip()
        if not option_text:
            QMessageBox.warning(self, "Warning", "Please enter an option.")
            return

        # Get weight (default to 1 if not provided or invalid)
        weight_text = self.weight_input.text().strip()
        try:
            weight = int(weight_text) if weight_text else 1
        except ValueError:
            weight = 1

        # Add to choices list
        choice = ChoiceItem(option_text, weight)
        self.choices.append(choice)
        self.choices_list.addItem(str(choice))

        # Clear inputs
        self.option_input.clear()
        self.weight_input.clear()

    def remove_option(self):
        current_row = self.choices_list.currentRow()
        if current_row >= 0:
            self.choices_list.takeItem(current_row)
            self.choices.pop(current_row)
        else:
            QMessageBox.warning(self, "Warning", "Please select an option to remove.")

    def decide(self):
        if not self.choices:
            QMessageBox.warning(self, "Warning", "Please add some options first.")
            return

        # Create weighted list
        weighted_choices = []
        for choice in self.choices:
            weighted_choices.extend([choice] * choice.weight)

        # Random selection
        selected = random.choice(weighted_choices)

        # Show result
        QMessageBox.information(self, "Decision", f"The choice is: {selected.text}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = IndecisionMachine()
    window.show()
    sys.exit(app.exec_())