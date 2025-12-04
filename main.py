"""
Главный файл запуска приложения ГОСТ Форматтер
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from gui import MainWindow


def main():
    """Запуск приложения с glassmorphism интерфейсом"""

    # Включаем высокое DPI масштабирование
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)

    # Устанавливаем глобальный шрифт
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    # Создаём и показываем главное окно
    window = MainWindow()
    window.show()

    # Центрируем окно на экране
    screen_geometry = app.desktop().availableGeometry()
    window_geometry = window.frameGeometry()
    center_point = screen_geometry.center()
    window_geometry.moveCenter(center_point)
    window.move(window_geometry.topLeft())

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
