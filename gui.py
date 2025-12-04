"""
Графический интерфейс в стиле Glassmorphism для форматирования документов по ГОСТ
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QLineEdit, QProgressBar, 
                             QFileDialog, QCheckBox, QFrame, QApplication, 
                             QGraphicsDropShadowEffect, QGraphicsBlurEffect)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QDragEnterEvent, QDropEvent
import sys
import os
import subprocess
import platform
from formatter import GOSTFormatter
from styles import *


class FormatterThread(QThread):
    """Поток для форматирования документа"""
    progress_updated = pyqtSignal(str, int)
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, input_file, output_file, add_page_numbers):
        super().__init__()
        self.input_file = input_file
        self.output_file = output_file
        self.add_page_numbers = add_page_numbers

    def run(self):
        try:
            formatter = GOSTFormatter(self.input_file, self.progress_callback)
            formatter.format_document(self.add_page_numbers)
            output = formatter.save(self.output_file)
            self.finished.emit(output)
        except Exception as e:
            self.error.emit(str(e))

    def progress_callback(self, message, percent):
        self.progress_updated.emit(message, percent)


class GlassPanel(QFrame):
    """Стеклянная панель"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("glassPanel")
        self.setStyleSheet(GLASS_PANEL_STYLE)

        # Тень для глубины
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 100))
        self.setGraphicsEffect(shadow)


class MainWindow(QMainWindow):
    """Главное окно приложения"""

    def __init__(self):
        super().__init__()
        self.drag_position = None
        self.output_file_path = None
        self.init_ui()
        self.formatter_thread = None

        # Включаем drag and drop
        self.setAcceptDrops(True)

    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle("ГОСТ Форматтер")
        self.setFixedSize(680, 720)

        # Убираем рамку окна и делаем фон прозрачным
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Центральный виджет (прозрачный)
        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        central_widget.setStyleSheet(CENTRAL_WIDGET_STYLE)
        self.setCentralWidget(central_widget)

        # Главный layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Стеклянная панель
        self.glass_panel = GlassPanel()
        panel_layout = QVBoxLayout(self.glass_panel)
        panel_layout.setContentsMargins(30, 25, 30, 25)
        panel_layout.setSpacing(16)

        # === ШАПКА ===
        header_layout = QHBoxLayout()
        header_layout.setSpacing(0)

        # Заголовок
        title_container = QVBoxLayout()
        title_container.setSpacing(4)

        self.title_label = QLabel("ГОСТ Форматтер")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setStyleSheet(TITLE_LABEL_STYLE)

        self.description_label = QLabel("Автоматическое форматирование документов по ГОСТ 7.32-2017")
        self.description_label.setObjectName("descriptionLabel")
        self.description_label.setStyleSheet(DESCRIPTION_LABEL_STYLE)

        title_container.addWidget(self.title_label)
        title_container.addWidget(self.description_label)

        header_layout.addLayout(title_container)
        header_layout.addStretch()

        # Кнопки управления
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(8)

        self.minimize_btn = QPushButton("−")
        self.minimize_btn.setStyleSheet(ICON_BUTTON_STYLE)
        self.minimize_btn.clicked.connect(self.showMinimized)
        self.minimize_btn.setCursor(Qt.PointingHandCursor)

        self.close_btn = QPushButton("✕")
        self.close_btn.setStyleSheet(ICON_BUTTON_STYLE + f"""
            QPushButton:hover {{
                background-color: {COLORS['error']};
                border: 1px solid {COLORS['error']};
            }}
        """)
        self.close_btn.clicked.connect(self.close)
        self.close_btn.setCursor(Qt.PointingHandCursor)

        controls_layout.addWidget(self.minimize_btn)
        controls_layout.addWidget(self.close_btn)

        header_layout.addLayout(controls_layout)
        panel_layout.addLayout(header_layout)

        # Разделитель
        divider = QFrame()
        divider.setStyleSheet(DIVIDER_STYLE)
        panel_layout.addWidget(divider)

        panel_layout.addSpacing(8)

        # === ВЫБОР ФАЙЛА ===
        file_section_label = QLabel("Выбор файла")
        file_section_label.setStyleSheet(SECTION_LABEL_STYLE)
        panel_layout.addWidget(file_section_label)

        file_layout = QHBoxLayout()
        file_layout.setSpacing(10)

        self.file_input = QLineEdit()
        self.file_input.setPlaceholderText("Выберите файл .docx или перетащите сюда")
        self.file_input.setStyleSheet(FILE_INPUT_STYLE)
        self.file_input.setReadOnly(True)

        self.browse_btn = QPushButton("Обзор")
        self.browse_btn.setStyleSheet(BUTTON_SECONDARY_STYLE)
        self.browse_btn.clicked.connect(self.browse_file)
        self.browse_btn.setCursor(Qt.PointingHandCursor)

        file_layout.addWidget(self.file_input, 1)
        file_layout.addWidget(self.browse_btn)

        panel_layout.addLayout(file_layout)

        panel_layout.addSpacing(12)

        # === НАСТРОЙКИ ===
        settings_label = QLabel("Настройки")
        settings_label.setStyleSheet(SECTION_LABEL_STYLE)
        panel_layout.addWidget(settings_label)

        self.page_numbers_checkbox = QCheckBox("Добавить номера страниц (кроме первой)")
        self.page_numbers_checkbox.setStyleSheet(CHECKBOX_STYLE)
        self.page_numbers_checkbox.setChecked(True)
        self.page_numbers_checkbox.setCursor(Qt.PointingHandCursor)
        panel_layout.addWidget(self.page_numbers_checkbox)

        panel_layout.addSpacing(8)

        # Информация
        info_text = "Отформатируем по ГОСТ, поставим правильные тире и кавычки"
        info_label = QLabel(info_text)
        info_label.setStyleSheet(INFO_PANEL_STYLE)
        info_label.setWordWrap(True)
        panel_layout.addWidget(info_label)

        panel_layout.addSpacing(12)

        # === КНОПКА ФОРМАТИРОВАНИЯ ===
        self.format_btn = QPushButton("Начать форматирование")
        self.format_btn.setStyleSheet(BUTTON_PRIMARY_STYLE)
        self.format_btn.clicked.connect(self.start_formatting)
        self.format_btn.setCursor(Qt.PointingHandCursor)
        self.format_btn.setEnabled(False)
        panel_layout.addWidget(self.format_btn)

        panel_layout.addSpacing(12)

        # === ПРОГРЕСС ===
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet(PROGRESS_BAR_STYLE)
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(False)
        panel_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setStyleSheet(STATUS_LABEL_STYLE)
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setVisible(False)
        panel_layout.addWidget(self.status_label)

        # === РЕЗУЛЬТАТ ===
        self.result_label = QLabel("")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setWordWrap(True)
        self.result_label.setVisible(False)
        panel_layout.addWidget(self.result_label)

        # Кнопка открытия
        self.open_doc_btn = QPushButton("Открыть документ")
        self.open_doc_btn.setStyleSheet(BUTTON_SUCCESS_STYLE)
        self.open_doc_btn.clicked.connect(self.open_document)
        self.open_doc_btn.setCursor(Qt.PointingHandCursor)
        self.open_doc_btn.setVisible(False)
        panel_layout.addWidget(self.open_doc_btn)

        panel_layout.addStretch()

        # Футер
        footer_label = QLabel("Разработано для студентов")
        footer_label.setStyleSheet(f"""
            QLabel {{
                color: {COLORS['text_secondary']};
                font-size: 11px;
                font-family: 'Segoe UI', Arial, sans-serif;
                background: transparent;
            }}
        """)
        footer_label.setAlignment(Qt.AlignCenter)
        panel_layout.addWidget(footer_label)

        main_layout.addWidget(self.glass_panel)

    # === DRAG AND DROP ===
    def dragEnterEvent(self, event: QDragEnterEvent):
        """Обработка входа перетаскиваемого файла"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1 and urls[0].toLocalFile().endswith('.docx'):
                event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent):
        """Обработка сброса файла"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1:
                file_path = urls[0].toLocalFile()
                if file_path.endswith('.docx'):
                    self.file_input.setText(file_path)
                    self.format_btn.setEnabled(True)
                    self.result_label.setVisible(False)
                    self.open_doc_btn.setVisible(False)
                else:
                    self.show_error("Поддерживаются только файлы .docx")

    def browse_file(self):
        """Выбор файла"""
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Выберите Word-файл", "", "Word Documents (*.docx)"
        )

        if file_name:
            self.file_input.setText(file_name)
            self.format_btn.setEnabled(True)
            self.result_label.setVisible(False)
            self.open_doc_btn.setVisible(False)

    def start_formatting(self):
        """Запуск форматирования"""
        input_file = self.file_input.text()

        if not input_file or not os.path.exists(input_file):
            self.show_error("Файл не найден")
            return

        name, ext = os.path.splitext(input_file)
        output_file = f"{name}_formatted{ext}"
        self.output_file_path = output_file

        self.format_btn.setEnabled(False)
        self.browse_btn.setEnabled(False)
        self.open_doc_btn.setVisible(False)

        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_label.setVisible(True)
        self.result_label.setVisible(False)

        self.formatter_thread = FormatterThread(
            input_file, output_file, self.page_numbers_checkbox.isChecked()
        )
        self.formatter_thread.progress_updated.connect(self.update_progress)
        self.formatter_thread.finished.connect(self.formatting_finished)
        self.formatter_thread.error.connect(self.formatting_error)
        self.formatter_thread.start()

    def update_progress(self, message, percent):
        """Обновление прогресса"""
        self.status_label.setText(message)
        self.progress_bar.setValue(percent)

    def formatting_finished(self, output_file):
        """Завершение форматирования"""
        self.progress_bar.setVisible(False)
        self.status_label.setVisible(False)
        self.output_file_path = output_file

        self.result_label.setText(
            f"Документ успешно отформатирован\n\n"
            f"Сохранён как: {os.path.basename(output_file)}"
        )
        self.result_label.setStyleSheet(SUCCESS_MESSAGE_STYLE)
        self.result_label.setVisible(True)

        self.open_doc_btn.setVisible(True)
        self.format_btn.setEnabled(True)
        self.browse_btn.setEnabled(True)

    def formatting_error(self, error_message):
        """Ошибка форматирования"""
        self.progress_bar.setVisible(False)
        self.status_label.setVisible(False)

        self.show_error(f"Ошибка: {error_message}")

        self.format_btn.setEnabled(True)
        self.browse_btn.setEnabled(True)

    def show_error(self, message):
        """Показ ошибки"""
        self.result_label.setText(message)
        self.result_label.setStyleSheet(ERROR_MESSAGE_STYLE)
        self.result_label.setVisible(True)
        self.open_doc_btn.setVisible(False)

    def open_document(self):
        """Открытие документа"""
        if not self.output_file_path or not os.path.exists(self.output_file_path):
            self.show_error("Файл не найден")
            return

        try:
            if platform.system() == 'Windows':
                os.startfile(self.output_file_path)
            elif platform.system() == 'Darwin':
                subprocess.run(['open', self.output_file_path])
            else:
                subprocess.run(['xdg-open', self.output_file_path])
        except Exception as e:
            self.show_error(f"Не удалось открыть файл: {str(e)}")

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_position:
            self.move(event.globalPos() - self.drag_position)
            event.accept()


def main():
    """Запуск"""
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))

    window = MainWindow()
    window.show()

    # Центрирование
    screen = app.desktop().availableGeometry()
    window_geometry = window.frameGeometry()
    center = screen.center()
    window_geometry.moveCenter(center)
    window.move(window_geometry.topLeft())

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
