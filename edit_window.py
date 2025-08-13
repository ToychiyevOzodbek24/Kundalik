from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QCalendarWidget,
    QListWidget, QTimeEdit, QLineEdit, QPushButton, QMessageBox
)
from PyQt5.QtCore import Qt, QTime
from PyQt5.QtGui import QFont
from file_manager import load_data, save_data


class EditWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rejalarni tahrirlash")
        self.resize(1200, 800)

        # Font sozlamasi
        self.font_main = QFont("Arial", 16)

        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # ===== Yuqori qism: Kalendar va Rejalar yonma-yon =====
        top_layout = QHBoxLayout()

        self.calendar = QCalendarWidget()
        self.calendar.setFont(self.font_main)
        self.calendar.setGridVisible(True)
        self.calendar.selectionChanged.connect(self.load_tasks_for_selected_date)
        self.calendar.setFixedHeight(350)
        top_layout.addWidget(self.calendar, 1)

        self.task_list = QListWidget()
        self.task_list.setFont(self.font_main)
        self.task_list.setFixedHeight(350)
        top_layout.addWidget(self.task_list, 1)

        main_layout.addLayout(top_layout)

        # ===== Pastki qism =====
        bottom_layout = QVBoxLayout()

        # Vaqt tanlash
        time_layout = QHBoxLayout()
        lbl_start = QLabel("Boshlanish:")
        lbl_start.setFont(self.font_main)
        time_layout.addWidget(lbl_start)

        self.start_time = QTimeEdit()
        self.start_time.setFont(self.font_main)
        self.start_time.setDisplayFormat("HH:mm")
        self.start_time.setTime(QTime.currentTime())
        time_layout.addWidget(self.start_time)

        lbl_end = QLabel("Tugash:")
        lbl_end.setFont(self.font_main)
        time_layout.addWidget(lbl_end)

        self.end_time = QTimeEdit()
        self.end_time.setFont(self.font_main)
        self.end_time.setDisplayFormat("HH:mm")
        self.end_time.setTime(QTime.currentTime())
        time_layout.addWidget(self.end_time)

        bottom_layout.addLayout(time_layout)

        # Reja matni
        self.text_input = QLineEdit()
        self.text_input.setFont(self.font_main)
        self.text_input.setPlaceholderText("Reja matnini kiriting...")
        self.text_input.setStyleSheet("padding: 8px;")
        bottom_layout.addWidget(self.text_input)

        # Tug‘ilgan kun matni
        self.birthday_input = QLineEdit()
        self.birthday_input.setFont(self.font_main)
        self.birthday_input.setPlaceholderText("Tug‘ilgan kun nomini kiriting (ixtiyoriy)")
        self.birthday_input.setStyleSheet("padding: 8px;")
        bottom_layout.addWidget(self.birthday_input)

        # Tugmalar
        btn_layout = QHBoxLayout()

        self.add_button = QPushButton("➕ Qo‘shish")
        self.add_button.setFont(QFont("Arial", 16, QFont.Bold))
        self.add_button.setStyleSheet(
            "background-color: #4CAF50; color: white; padding: 10px 18px; border-radius: 6px;"
        )
        self.add_button.clicked.connect(self.add_task)

        self.delete_button = QPushButton("❌ O‘chirish")
        self.delete_button.setFont(QFont("Arial", 16, QFont.Bold))
        self.delete_button.setStyleSheet(
            "background-color: #F44336; color: white; padding: 10px 18px; border-radius: 6px;"
        )
        self.delete_button.clicked.connect(self.delete_task)

        btn_layout.addWidget(self.add_button)
        btn_layout.addWidget(self.delete_button)
        bottom_layout.addLayout(btn_layout)

        main_layout.addLayout(bottom_layout)

        # Ma'lumotlarni yuklash
        self.load_tasks_for_selected_date()

    def load_tasks_for_selected_date(self):
        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        data = load_data()
        tasks = data.get(selected_date, [])

        self.task_list.clear()
        for t in tasks:
            if t.get("birthday"):
                self.task_list.addItem(f"🎂 Tug‘ilgan kun: {t['birthday']}")
            else:
                self.task_list.addItem(f"⏰ {t['start']} - {t['end']}: {t['text']}")

    def add_task(self):
        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        start = self.start_time.time().toString("HH:mm")
        end = self.end_time.time().toString("HH:mm")
        text = self.text_input.text().strip()
        birthday = self.birthday_input.text().strip()

        if not text and not birthday:
            QMessageBox.warning(self, "Xato", "Iltimos, reja matni yoki tug‘ilgan kun kiriting.")
            return

        if start >= end and not birthday:
            QMessageBox.warning(self, "Xato", "Boshlanish vaqti tugash vaqtidan kichik bo‘lishi kerak.")
            return

        data = load_data()
        if selected_date not in data:
            data[selected_date] = []

        data[selected_date].append({
            "start": start,
            "end": end,
            "text": text,
            "birthday": birthday
        })

        save_data(data)
        self.load_tasks_for_selected_date()
        self.text_input.clear()
        self.birthday_input.clear()

    def delete_task(self):
        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        selected_row = self.task_list.currentRow()

        if selected_row == -1:
            QMessageBox.warning(self, "Xato", "Iltimos, o‘chirish uchun reja tanlang.")
            return

        data = load_data()
        if selected_date in data and 0 <= selected_row < len(data[selected_date]):
            del data[selected_date][selected_row]
            save_data(data)
            self.load_tasks_for_selected_date()
