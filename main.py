# main.py
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from file_manager import load_data
from edit_window import EditWindow


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kundalik Rejalari")
        self.resize(900, 800)

        layout = QVBoxLayout()
        self.setLayout(layout)

        # Sana sarlavhasi
        today = QDate.currentDate().toString("yyyy-MM-dd")
        self.date_label = QLabel(f"Bugungi sana: {today}")
        self.date_label.setFont(QFont("Arial", 18, QFont.Bold))
        self.date_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.date_label)

        # Rejalar ro'yxati
        self.task_list = QListWidget()
        layout.addWidget(self.task_list)

        # Tahrirlash tugmasi
        self.edit_button = QPushButton("✏️ Rejalarni tahrirlash")
        self.edit_button.setFont(QFont("Arial", 16, QFont.Bold))
        self.edit_button.setStyleSheet("background-color: #2196F3; color: white; padding: 10px;")
        self.edit_button.clicked.connect(self.open_edit_window)
        layout.addWidget(self.edit_button)

        self.load_today_tasks()

    def load_today_tasks(self):
        today = QDate.currentDate().toString("yyyy-MM-dd")
        data = load_data()
        tasks = data.get(today, [])

        self.task_list.clear()
        for t in tasks:
            if t.get("birthday"):
                self.task_list.addItem(f"🎂 Tug‘ilgan kun: {t['birthday']}")
            else:
                self.task_list.addItem(f"⏰ {t['start']} - {t['end']}: {t['text']}")

    def open_edit_window(self):
        self.edit_window = EditWindow()
        self.edit_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
