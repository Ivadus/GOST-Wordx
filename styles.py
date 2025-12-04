"""
Стили для GUI - чистый современный дизайн с glassmorphism
"""

# Цветовая схема - яркая и контрастная
COLORS = {
    'bg_main': 'transparent',       # Полностью прозрачный фон
    'bg_secondary': '#131827',      
    'glass': 'rgba(30, 41, 59, 0.8)',  # Полупрозрачный синевато-серый
    'glass_hover': 'rgba(30, 41, 59, 0.9)',
    'border': 'rgba(148, 163, 184, 0.3)',  # Светлые границы
    'border_hover': 'rgba(148, 163, 184, 0.5)',
    'text_primary': '#F1F5F9',      # Почти белый
    'text_secondary': '#94A3B8',    # Светло-серый
    'accent': '#3B82F6',            # Чистый синий
    'accent_hover': '#60A5FA',
    'accent_dark': '#2563EB',
    'success': '#10B981',           # Чистый зелёный
    'success_hover': '#34D399',
    'error': '#EF4444',             # Чистый красный
    'shadow': 'rgba(0, 0, 0, 0.6)',
}

# Главное окно - прозрачное
MAIN_WINDOW_STYLE = """
    QMainWindow {
        background-color: transparent;
    }
"""

# Центральный виджет - прозрачный
CENTRAL_WIDGET_STYLE = """
    QWidget#centralWidget {
        background-color: transparent;
    }
"""

# Стеклянная панель
GLASS_PANEL_STYLE = f"""
    QFrame#glassPanel {{
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border']};
        border-radius: 16px;
    }}
"""

# Заголовок
TITLE_LABEL_STYLE = f"""
    QLabel#titleLabel {{
        color: {COLORS['text_primary']};
        font-size: 28px;
        font-weight: 600;
        font-family: 'Segoe UI', Arial, sans-serif;
        background: transparent;
        padding: 0px;
        margin: 0px;
    }}
"""

# Описание
DESCRIPTION_LABEL_STYLE = f"""
    QLabel#descriptionLabel {{
        color: {COLORS['text_secondary']};
        font-size: 13px;
        font-weight: 400;
        font-family: 'Segoe UI', Arial, sans-serif;
        background: transparent;
        padding: 0px;
        margin: 0px;
    }}
"""

# Поле выбора файла
FILE_INPUT_STYLE = f"""
    QLineEdit {{
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        color: {COLORS['text_primary']};
        font-size: 13px;
        font-weight: 400;
        padding: 10px 12px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    QLineEdit:focus {{
        border: 1px solid {COLORS['accent']};
        background-color: {COLORS['glass_hover']};
    }}
    QLineEdit:hover {{
        background-color: {COLORS['glass_hover']};
    }}
    QLineEdit::placeholder {{
        color: {COLORS['text_secondary']};
    }}
"""

# Основная кнопка
BUTTON_PRIMARY_STYLE = f"""
    QPushButton {{
        background-color: {COLORS['accent']};
        border: none;
        border-radius: 8px;
        color: #FFFFFF;
        font-size: 14px;
        font-weight: 600;
        padding: 12px 24px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    QPushButton:hover {{
        background-color: {COLORS['accent_hover']};
    }}
    QPushButton:pressed {{
        background-color: {COLORS['accent_dark']};
    }}
    QPushButton:disabled {{
        background-color: rgba(59, 130, 246, 0.3);
        color: rgba(255, 255, 255, 0.5);
    }}
"""

# Вторичная кнопка
BUTTON_SECONDARY_STYLE = f"""
    QPushButton {{
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        color: {COLORS['text_primary']};
        font-size: 13px;
        font-weight: 500;
        padding: 10px 20px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    QPushButton:hover {{
        background-color: {COLORS['glass_hover']};
        border: 1px solid {COLORS['border_hover']};
    }}
    QPushButton:pressed {{
        background-color: {COLORS['glass']};
    }}
"""

# Кнопка успеха
BUTTON_SUCCESS_STYLE = f"""
    QPushButton {{
        background-color: {COLORS['success']};
        border: none;
        border-radius: 8px;
        color: #FFFFFF;
        font-size: 14px;
        font-weight: 600;
        padding: 12px 24px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    QPushButton:hover {{
        background-color: {COLORS['success_hover']};
    }}
    QPushButton:pressed {{
        background-color: #059669;
    }}
"""

# Иконочная кнопка
ICON_BUTTON_STYLE = f"""
    QPushButton {{
        background-color: transparent;
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        color: {COLORS['text_primary']};
        font-size: 16px;
        font-weight: 600;
        padding: 8px;
        min-width: 40px;
        max-width: 40px;
        min-height: 40px;
        max-height: 40px;
    }}
    QPushButton:hover {{
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border_hover']};
    }}
    QPushButton:pressed {{
        background-color: {COLORS['glass_hover']};
    }}
"""

# Прогресс бар
PROGRESS_BAR_STYLE = f"""
    QProgressBar {{
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        text-align: center;
        color: {COLORS['text_primary']};
        font-size: 12px;
        font-weight: 500;
        height: 20px;
    }}
    QProgressBar::chunk {{
        background-color: {COLORS['accent']};
        border-radius: 7px;
    }}
"""

# Статус
STATUS_LABEL_STYLE = f"""
    QLabel#statusLabel {{
        color: {COLORS['text_secondary']};
        font-size: 12px;
        font-weight: 400;
        font-family: 'Segoe UI', Arial, sans-serif;
        background: transparent;
        padding: 4px 0px;
    }}
"""

# Чекбокс
CHECKBOX_STYLE = f"""
    QCheckBox {{
        color: {COLORS['text_primary']};
        font-size: 13px;
        font-weight: 400;
        font-family: 'Segoe UI', Arial, sans-serif;
        spacing: 8px;
        background: transparent;
        padding: 4px;
    }}
    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
        border-radius: 4px;
        border: 1px solid {COLORS['border']};
        background-color: {COLORS['glass']};
    }}
    QCheckBox::indicator:hover {{
        border: 1px solid {COLORS['border_hover']};
        background-color: {COLORS['glass_hover']};
    }}
    QCheckBox::indicator:checked {{
        background-color: {COLORS['accent']};
        border: 1px solid {COLORS['accent']};
    }}
    QCheckBox::indicator:checked:hover {{
        background-color: {COLORS['accent_hover']};
    }}
"""

# Сообщение успеха
SUCCESS_MESSAGE_STYLE = f"""
    QLabel {{
        background-color: rgba(16, 185, 129, 0.1);
        border: 1px solid {COLORS['success']};
        border-radius: 8px;
        color: {COLORS['success']};
        font-size: 13px;
        font-weight: 500;
        padding: 12px 16px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
"""

# Сообщение ошибки
ERROR_MESSAGE_STYLE = f"""
    QLabel {{
        background-color: rgba(239, 68, 68, 0.1);
        border: 1px solid {COLORS['error']};
        border-radius: 8px;
        color: {COLORS['error']};
        font-size: 13px;
        font-weight: 500;
        padding: 12px 16px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
"""

# Разделитель
DIVIDER_STYLE = f"""
    QFrame {{
        background-color: {COLORS['border']};
        max-height: 1px;
        min-height: 1px;
        border: none;
    }}
"""

# Информационная панель
INFO_PANEL_STYLE = f"""
    QLabel {{
        color: {COLORS['text_secondary']};
        font-size: 12px;
        font-weight: 400;
        font-family: 'Segoe UI', Arial, sans-serif;
        background-color: {COLORS['glass']};
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        padding: 12px;
    }}
"""

# Метка секции
SECTION_LABEL_STYLE = f"""
    QLabel {{
        color: {COLORS['text_primary']};
        font-size: 13px;
        font-weight: 600;
        font-family: 'Segoe UI', Arial, sans-serif;
        background: transparent;
        padding: 0px;
        margin: 0px;
    }}
"""
